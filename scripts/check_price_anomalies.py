"""Pre-trial price / volume anomaly audit for the S&P 500 point-in-time data (statarb-research protocol v1 ข้อ 2, H-001).

Reads the same data contract as `scripts/test_h001_hedge_ratio.py` (`prices` + `membership` in `data/usmart_sp500/`)
and lists suspicious data per asset. It uses prices, volume and membership only, never strategy returns, so running it is
not a trial. It does not drop anything: a person decides what to exclude or fix and records the list with reasons in the
vault before the first experiment.

Window checked per asset: every month the asset is a member, extended back FORMATION_MONTHS (pairs are formed on the 12
months before) and forward TRADING_MONTHS (positions are held 6 months after), the same horizons as H-001.

Checks (thresholds are printed with every run and can be changed by flag before seeing any backtest result):
  extreme-return        |daily simple return| >= --extreme-ret
  spike-reversal        |r_t| >= --spike-ret and r_{t+1} has the opposite sign with |r_{t+1}| >= --reversal-ret
  internal-gap          >= --gap-days consecutive market days without a price between the asset's first and last price
  ends-while-member     last price falls inside a membership month (coverage stops while the stock is still in the index)
  late-start            first price is inside the window, so the asset cannot have 12 full formation months
  member-no-price       a membership month with no price at all
  stale-price           >= --stale-days consecutive identical adj_close
  zero-volume           >= --zero-vol-days days with volume <= 0 or missing while a price exists (needs `volume`)
  low-dollar-volume     >= --low-dvol-months member months whose median price*volume is < --low-dvol-ratio of the
                        cross-sectional median of all members that month (wrong-company / ticker-reuse signal; needs `volume`)
  multi-ticker          more than one `ticker` label under one asset_id (info: check the mapping)

Usage:
  uv run python scripts/check_price_anomalies.py --self-test
  uv run python scripts/check_price_anomalies.py                       # data/usmart_sp500 → anomaly_report.csv there
  uv run python scripts/check_price_anomalies.py --data-dir <dir> --out <csv>
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_REL = "data/usmart_sp500"
FORMATION_MONTHS = 12  # same as H-001
TRADING_MONTHS = 6     # same as H-001
MARKET_DAY_SHARE = 0.5  # a date is a market day when at least this share of the max daily asset count has a price

DEFAULTS = dict(
    extreme_ret=0.50, spike_ret=0.25, reversal_ret=0.20, gap_days=5, stale_days=5,
    zero_vol_days=5, low_dvol_ratio=0.01, low_dvol_months=3,
)
REPORT_COLS = ["asset_id", "ticker", "check", "start", "end", "n", "value", "detail"]


def read_table(base: Path, stem: str) -> tuple[pd.DataFrame, Path]:
    for ext, reader in ((".parquet", pd.read_parquet), (".csv.gz", pd.read_csv), (".csv", pd.read_csv)):
        p = base / f"{stem}{ext}"
        if p.is_file():
            return reader(p), p
    raise SystemExit(f"ไม่พบ {stem}.parquet / .csv.gz / .csv ใน {base}")


def monthly_membership(memb: pd.DataFrame, months: pd.PeriodIndex) -> pd.DataFrame:
    """(ym, asset_id) rows, same semantics as test_h001_hedge_ratio.py."""
    memb = memb.copy()
    memb["asset_id"] = memb["asset_id"].astype(str)
    if "month" in memb.columns or "as_of_date" in memb.columns:
        if "month" in memb.columns:
            memb["ym"] = memb["month"].map(lambda x: pd.Period(str(x)[:7], "M"))
        else:
            memb["ym"] = pd.to_datetime(memb["as_of_date"]).dt.to_period("M")
        return memb[["ym", "asset_id"]].drop_duplicates()
    if "start_date" in memb.columns:
        start = pd.to_datetime(memb["start_date"]).dt.to_period("M")
        end = pd.to_datetime(memb.get("end_date")).dt.to_period("M") if "end_date" in memb.columns else None
        rows = []
        for i, a in enumerate(memb["asset_id"]):
            e = end.iloc[i] if end is not None and pd.notna(end.iloc[i]) else months.max()
            for ym in months[(months >= start.iloc[i]) & (months <= e)]:
                rows.append((ym, a))
        return pd.DataFrame(rows, columns=["ym", "asset_id"]).drop_duplicates()
    raise SystemExit("membership ต้องเป็นรูปแบบรายเดือน (month/as_of_date) หรือช่วงวัน (start_date/end_date)")


def runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """Inclusive (start, end) index pairs of consecutive True values."""
    out, start = [], None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(mask) - 1))
    return out


def audit(prices: pd.DataFrame, memb: pd.DataFrame, th: dict) -> pd.DataFrame:
    prices = prices.copy()
    prices["date"] = pd.to_datetime(prices["date"])
    prices["asset_id"] = prices["asset_id"].astype(str)
    close = prices.pivot(index="date", columns="asset_id", values="adj_close").sort_index()
    has_vol = "volume" in prices.columns
    vol = prices.pivot(index="date", columns="asset_id", values="volume").reindex_like(close) if has_vol else None
    tickers = {}
    if "ticker" in prices.columns:
        tickers = prices.dropna(subset=["ticker"]).groupby("asset_id")["ticker"].agg(lambda s: sorted(set(map(str, s))))

    months = pd.period_range(close.index.min().to_period("M"), close.index.max().to_period("M"), freq="M")
    mm = monthly_membership(memb, months)
    member = {a: set(g["ym"]) for a, g in mm.groupby("asset_id")}

    counts = close.notna().sum(axis=1)
    market_days = close.index[counts >= MARKET_DAY_SHARE * counts.max()]
    close = close.reindex(market_days)
    vol = vol.reindex(market_days) if has_vol else None
    ret = close.pct_change(fill_method=None)
    day_ym = market_days.to_period("M")

    rows: list[dict] = []

    def add(a, check, s=None, e=None, n=None, value=None, detail=""):
        t = tickers.get(a, []) if len(tickers) else []
        rows.append(dict(asset_id=a, ticker="|".join(t), check=check,
                         start=None if s is None else str(pd.Timestamp(s).date()),
                         end=None if e is None else str(pd.Timestamp(e).date()),
                         n=n, value=value, detail=detail))

    # cross-sectional median dollar volume of members, per month
    xs_med = None
    if has_vol:
        dvol = (close * vol).where(vol > 0)
        m_dvol = dvol.groupby(day_ym).median()  # month x asset median daily dollar volume
        member_mask = pd.DataFrame(False, index=m_dvol.index, columns=m_dvol.columns)
        for a, ms in member.items():
            if a in member_mask.columns:
                member_mask.loc[member_mask.index.isin(list(ms)), a] = True
        xs_med = m_dvol.where(member_mask).median(axis=1)

    all_assets = sorted(set(close.columns) | set(member))
    for a in all_assets:
        ms = member.get(a, set())
        if not ms:
            continue  # priced but never a member: not in the universe
        window = set()
        for m in ms:
            window.update(pd.period_range(m - FORMATION_MONTHS, m + TRADING_MONTHS, freq="M"))
        in_win = day_ym.isin(list(window))
        in_member = day_ym.isin(list(ms))

        if a not in close.columns:
            add(a, "member-no-price", min(ms).start_time, max(ms).end_time, n=len(ms), detail="ไม่มีราคาเลยใน prices")
            continue
        c = close[a].to_numpy(dtype=float)
        have = np.isfinite(c)

        # membership months without any price
        priced_months = set(day_ym[have])
        missing_m = sorted(m for m in ms if m not in priced_months and m in set(day_ym))
        if missing_m:
            add(a, "member-no-price", missing_m[0].start_time, missing_m[-1].end_time, n=len(missing_m),
                detail="เดือนที่เป็นสมาชิกแต่ไม่มีราคา")

        if not have.any():
            continue
        first, last = int(np.argmax(have)), int(len(have) - 1 - np.argmax(have[::-1]))
        win_idx = np.flatnonzero(in_win)
        if len(win_idx) and first > win_idx[0]:
            add(a, "late-start", market_days[first], None, value=None,
                detail=f"ราคาแรก {market_days[first].date()} อยู่ในช่วงที่ต้องใช้ (เริ่ม {market_days[win_idx[0]].date()})")
        # coverage stops before the last market day of the last membership month inside the data
        member_day_idx = np.flatnonzero(in_member)
        if len(member_day_idx) and last < member_day_idx[-1]:
            after = sorted({m for m in ms if m >= market_days[last].to_period("M")})
            add(a, "ends-while-member", market_days[last], market_days[member_day_idx[-1]], n=len(after),
                detail="ราคาหยุดขณะยังเป็นสมาชิก (ดู D-1 ใน H-001)")

        # internal gaps
        internal = np.zeros(len(have), dtype=bool)
        internal[first:last + 1] = ~have[first:last + 1]
        for s, e in runs(internal & in_win):
            if e - s + 1 >= th["gap_days"]:
                add(a, "internal-gap", market_days[s], market_days[e], n=e - s + 1)

        r = ret[a].to_numpy(dtype=float)
        ok = np.isfinite(r) & in_win
        for i in np.flatnonzero(ok & (np.abs(r) >= th["extreme_ret"])):
            add(a, "extreme-return", market_days[i], None, value=round(float(r[i]), 4))
        for i in np.flatnonzero(ok[:-1] & (np.abs(r[:-1]) >= th["spike_ret"])):
            nxt = r[i + 1]
            if np.isfinite(nxt) and np.sign(nxt) == -np.sign(r[i]) and abs(nxt) >= th["reversal_ret"]:
                add(a, "spike-reversal", market_days[i], market_days[i + 1], value=round(float(r[i]), 4),
                    detail=f"วันถัดไป {nxt:+.4f}")

        same = np.zeros(len(c), dtype=bool)
        same[1:] = have[1:] & have[:-1] & (c[1:] == c[:-1])
        for s, e in runs(same & in_win):
            if e - s + 2 >= th["stale_days"]:  # a run of k equal diffs = k+1 identical closes
                add(a, "stale-price", market_days[s - 1], market_days[e], n=e - s + 2, value=float(c[s]))

        if has_vol:
            v = vol[a].to_numpy(dtype=float)
            zero = have & in_win & ~(np.isfinite(v) & (v > 0))
            if zero.sum() >= th["zero_vol_days"]:
                zi = np.flatnonzero(zero)
                add(a, "zero-volume", market_days[zi[0]], market_days[zi[-1]], n=int(zero.sum()))
            ratio = (m_dvol[a] / xs_med).reindex(sorted(ms)).dropna()
            low = ratio[ratio < th["low_dvol_ratio"]]
            if len(low) >= th["low_dvol_months"]:
                add(a, "low-dollar-volume", low.index.min().start_time, low.index.max().end_time, n=len(low),
                    value=round(float(low.min()), 6), detail="ค่า = อัตราส่วนต่ำสุดเทียบ median ของสมาชิกเดือนนั้น")

        if len(tickers) and len(tickers.get(a, [])) > 1:
            add(a, "multi-ticker", detail="ticker ใต้ asset_id เดียว: " + ", ".join(tickers[a]))

    return pd.DataFrame(rows, columns=REPORT_COLS)


def summarize(rep: pd.DataFrame, th: dict, inputs: list[Path], n_members: int) -> None:
    print("== price/volume anomaly audit (ไม่ใช้ผลกลยุทธ์ · ไม่นับเป็น trial)")
    for p in inputs:
        print(f"  input {p.name}  sha256={hashlib.sha256(p.read_bytes()).hexdigest()[:16]}…")
    print("  thresholds " + " · ".join(f"{k}={v}" for k, v in th.items())
          + f" · window = member months −{FORMATION_MONTHS}/+{TRADING_MONTHS}")
    print(f"  assets that were ever members: {n_members} · flagged assets: {rep.asset_id.nunique()} · flags: {len(rep)}")
    if rep.empty:
        return
    for check, g in rep.groupby("check"):
        print(f"    {check}: {len(g)} flags on {g.asset_id.nunique()} assets")
    top = rep.groupby("asset_id").agg(ticker=("ticker", "first"), n_flags=("check", "size"),
                                       checks=("check", lambda s: ",".join(sorted(set(s)))))
    print("  most-flagged assets:")
    for a, r in top.sort_values("n_flags", ascending=False).head(25).iterrows():
        print(f"    {a} ({r.ticker or '-'}): {r.n_flags} · {r.checks}")


# ---------------------------------------------------------------- self-test (synthetic data with planted anomalies)
def _synthetic() -> tuple[pd.DataFrame, pd.DataFrame]:
    rng = np.random.default_rng(7)
    days = pd.bdate_range("2015-01-01", "2017-12-31")
    rows = []
    for k in range(30):
        a = f"A{k:02d}"
        p = 50 * np.exp(np.cumsum(rng.normal(0, 0.015, len(days))))
        v = rng.uniform(1e6, 3e6, len(days))
        keep = np.ones(len(days), dtype=bool)
        if a == "A01":
            p[300] *= 1.6                      # one-day spike that reverts
        if a == "A02":
            keep[400:412] = False              # 12-day internal gap
        if a == "A03":
            p[500:508] = p[500]                # 8 identical closes
        if a == "A04":
            v[200:210] = 0                     # 10 zero-volume days
        if a == "A05":
            v = v * 1e-4                       # tiny dollar volume (wrong company)
        if a == "A06":
            keep[600:] = False                 # coverage stops while still a member
        if a == "A07":
            continue                           # member with no prices at all
        if a == "A08":
            p[650:] *= 0.3                     # one-day -70% level shift
        for i in np.flatnonzero(keep):
            rows.append((days[i], a, p[i], v[i], "T" + a if a != "A09" or i < 300 else "NEWTK"))
    prices = pd.DataFrame(rows, columns=["date", "asset_id", "adj_close", "volume", "ticker"])
    memb = pd.DataFrame({"asset_id": [f"A{k:02d}" for k in range(30)], "gics_sector": "X",
                         "start_date": "2016-01-01", "end_date": [None] * 30})
    return prices, memb


def self_test() -> int:
    prices, memb = _synthetic()
    with tempfile.TemporaryDirectory() as d:  # round-trip through files like a real run
        prices.to_csv(Path(d) / "prices.csv", index=False)
        memb.to_csv(Path(d) / "membership.csv", index=False)
        p, _ = read_table(Path(d), "prices")
        m, _ = read_table(Path(d), "membership")
    rep = audit(p, m, dict(DEFAULTS))
    got = {(r.asset_id, r.check) for r in rep.itertuples()}
    expect = {("A01", "spike-reversal"), ("A01", "extreme-return"), ("A02", "internal-gap"), ("A03", "stale-price"),
              ("A04", "zero-volume"), ("A05", "low-dollar-volume"), ("A06", "ends-while-member"),
              ("A07", "member-no-price"), ("A08", "extreme-return"), ("A09", "multi-ticker")}
    missing = expect - got
    clean = {a for a, _ in got} - {e[0] for e in expect}
    if missing or clean:
        print(f"FAIL: missing={sorted(missing)} unexpected assets flagged={sorted(clean)}")
        print(rep.to_string())
        return 1
    if ("A08", "spike-reversal") in got:
        print("FAIL: a permanent level shift (A08) must not be reported as spike-reversal")
        return 1
    print(f"PASS: price anomaly self-test ({len(expect)} planted anomalies found, 20 clean assets not flagged)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--data-dir", default=str(VAULT / DEFAULT_DATA_REL))
    ap.add_argument("--out", help="CSV report path (default: <data-dir>/anomaly_report.csv, gitignored)")
    for k, v in DEFAULTS.items():
        ap.add_argument("--" + k.replace("_", "-"), type=type(v), default=v)
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    th = {k: getattr(args, k) for k in DEFAULTS}
    base = Path(args.data_dir)
    prices, pp = read_table(base, "prices")
    memb, mp = read_table(base, "membership")
    missing = {"date", "asset_id", "adj_close"} - set(prices.columns)
    if missing:
        raise SystemExit(f"{pp.name} ขาดคอลัมน์บังคับ: {sorted(missing)}")
    if "volume" not in prices.columns:
        print("  หมายเหตุ: prices ไม่มีคอลัมน์ volume จึงข้าม zero-volume และ low-dollar-volume")
    rep = audit(prices, memb, th)
    out = Path(args.out) if args.out else base / "anomaly_report.csv"
    rep.to_csv(out, index=False)
    n_members = memb["asset_id"].astype(str).nunique()
    summarize(rep, th, [pp, mp], n_members)
    print(f"  wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
