"""Check a code-side H-001 price export against the vault spec (articles/h001-data-export-spec.md) and an outside source.

Read-only audit of `prices.csv.gz` (+ `MANIFEST.txt`) produced by the code repo. It never uses strategy returns, so
running it is not a trial.

Checks on the file itself:
  sha256 against MANIFEST · duplicate (date, asset_id) · weekend rows · non-positive prices · one shared trading calendar
  decimals of adj_close / adj_open (uSmart rounds to 3)
  rounding bound per asset and year: max over the year of 0.0005 / price, in bps (worst relative error of a 3-decimal price)

Cross-check with Yahoo's public chart endpoint (`--yahoo`, cached under data/source_checks/yahoo/, gitignored). Yahoo is a
third party with its own errors, so agreement supports the export and disagreement is a lead to inspect, not proof:
  daily return of adj_close  vs  Yahoo adjclose (split + dividend adjusted)          → total-return check
  adj_close * volume          vs  Yahoo close * volume (both split-adjusted = raw $)   → volume-formula check
  adj_open / adj_close        vs  Yahoo open / close (same factor within a day)        → open uses the close factor
  returns on Yahoo split dates (an unadjusted split would show as a large jump)

`--anomalies` also runs scripts/check_price_anomalies.py with a TEMPORARY membership in which every asset is a member over
the whole file in one sector. That membership is only for exercising the audit on a pilot export, never for a backtest.

Usage:
  uv run python scripts/check_price_export.py <export_dir> [--yahoo] [--anomalies]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
YAHOO_DIR = VAULT / "data" / "source_checks" / "yahoo"
UA = {"User-Agent": "Mozilla/5.0 (research-client)"}


def bps(x) -> float:
    return float(x) * 1e4


def file_checks(export: Path) -> pd.DataFrame:
    path = export / "prices.csv.gz"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest = (export / "MANIFEST.txt").read_text(encoding="utf-8") if (export / "MANIFEST.txt").is_file() else ""
    m = re.search(r"prices\.csv\.gz:\s*([0-9a-f]{64})", manifest)
    print(f"== file · {path}")
    print(f"  sha256 {digest[:16]}… · MANIFEST {'match' if m and m.group(1) == digest else 'MISMATCH or missing'}")

    raw = pd.read_csv(path, dtype=str)
    df = raw.copy()
    df["date"] = pd.to_datetime(df["date"])
    for c in ("adj_close", "adj_open", "volume"):
        if c in df:
            df[c] = df[c].astype(float)
    print(f"  rows {len(df)} · assets {df.asset_id.nunique()} · dates {df.date.nunique()} "
          f"({df.date.min().date()}..{df.date.max().date()}) · columns {list(raw.columns)}")
    print(f"  duplicate (date, asset_id): {int(df.duplicated(['date', 'asset_id']).sum())} · "
          f"weekend rows: {int((df.date.dt.day_of_week >= 5).sum())} · "
          f"non-positive adj_close/adj_open: {int((df.adj_close <= 0).sum() + (df.get('adj_open', pd.Series(dtype=float)) <= 0).sum())}")

    dates = set(df.date)
    for a, g in df.groupby("asset_id"):
        span = {d for d in dates if g.date.min() <= d <= g.date.max()}
        missing = len(span - set(g.date))
        if missing:
            print(f"  {a}: {missing} shared trading dates missing inside its own span")
    print(f"  assets missing shared dates inside their span: "
          f"{sum(1 for a, g in df.groupby('asset_id') if len({d for d in dates if g.date.min() <= d <= g.date.max()} - set(g.date)))}")

    for c in ("adj_close", "adj_open"):
        if c in raw:
            dec = raw[c].str.split(".").str[1].fillna("").str.len()
            print(f"  {c} decimals: max {int(dec.max())} · rows with > 3 decimals: {int((dec > 3).sum())}")

    print("  rounding bound 0.0005 / price per asset, worst year (bps):")
    df["year"] = df.date.dt.year
    for a, g in df.groupby("asset_id"):
        t = g.ticker.iloc[0] if "ticker" in g else ""
        worst = {}
        for c in ("adj_close", "adj_open"):
            if c in g:
                per_year = g.groupby("year")[c].min().map(lambda p: bps(0.0005 / p))
                worst[c] = (per_year.idxmax(), per_year.max())
        print(f"    {a} ({t}): " + " · ".join(f"{c} max {v:.4f} bps in {y}" for c, (y, v) in worst.items()))
    return df


def yahoo(ticker: str, start: pd.Timestamp, end: pd.Timestamp) -> tuple[pd.DataFrame, dict, Path]:
    YAHOO_DIR.mkdir(parents=True, exist_ok=True)
    path = YAHOO_DIR / f"{ticker}.json"
    if not path.is_file():
        p1, p2 = int(start.timestamp()), int((end + pd.Timedelta(days=2)).timestamp())
        url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1={p1}&period2={p2}"
               "&interval=1d&events=div%2Csplit&includeAdjustedClose=true")
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            path.write_bytes(r.read())
        (YAHOO_DIR / "DOWNLOADED").write_text(date.today().isoformat() + "\n")
    res = json.loads(path.read_text())["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    tz = res["meta"].get("exchangeTimezoneName", "America/New_York")
    d = pd.DataFrame({
        "date": pd.to_datetime(res["timestamp"], unit="s", utc=True).tz_convert(tz).tz_localize(None).normalize(),
        "y_open": q["open"], "y_close": q["close"], "y_volume": q["volume"],
        "y_adj": res["indicators"]["adjclose"][0]["adjclose"],
    })
    return d, res.get("events", {}), path


def yahoo_checks(df: pd.DataFrame) -> None:
    dl = (YAHOO_DIR / "DOWNLOADED").read_text().strip() if (YAHOO_DIR / "DOWNLOADED").is_file() else "?"
    print(f"== cross-check with Yahoo chart endpoint (cached {dl})")
    for a, g in df.groupby("asset_id"):
        t = g.ticker.iloc[0]
        y, events, path = yahoo(t, g.date.min(), g.date.max())
        print(f"  {t} ({a}) · Yahoo file sha256 {hashlib.sha256(path.read_bytes()).hexdigest()[:16]}…")
        m = g.merge(y, on="date", how="outer", indicator=True)
        inside = (m.date >= g.date.min()) & (m.date <= g.date.max())
        print(f"    dates only in export: {int(((m._merge == 'left_only') & inside).sum())} · "
              f"only in Yahoo: {int(((m._merge == 'right_only') & inside).sum())}")
        b = m[m._merge == "both"].sort_values("date").reset_index(drop=True)

        r_us = b.adj_close.pct_change()
        r_y = b.y_adj.pct_change()
        diff = (r_us - r_y).abs().map(bps).iloc[1:]
        print(f"    |daily return diff| adj_close vs Yahoo adjclose (bps): median {diff.median():.4f} · "
              f"p99 {diff.quantile(.99):.4f} · max {diff.max():.4f} · days > 1 bps: {int((diff > 1).sum())} of {len(diff)}")
        for i in diff.nlargest(3).index:
            print(f"      {b.date[i].date()}: export {bps(r_us[i]):+.2f} bps · Yahoo {bps(r_y[i]):+.2f} bps")

        if "volume" in b:
            ratio = (b.adj_close * b.volume) / (b.y_close * b.y_volume)
            ratio = ratio[np.isfinite(ratio) & (b.y_volume > 0)]
            print(f"    dollar volume ratio export/Yahoo: median {ratio.median():.4f} · "
                  f"p1 {ratio.quantile(.01):.4f} · p99 {ratio.quantile(.99):.4f}")
        if "adj_open" in b:
            f = ((b.adj_open / b.adj_close) / (b.y_open / b.y_close) - 1).abs().map(bps)
            print(f"    |open/close ratio diff| vs Yahoo (bps): median {f.median():.4f} · p99 {f.quantile(.99):.4f} · "
                  f"max {f.max():.4f}")

        splits = events.get("splits", {})
        for s in sorted(splits.values(), key=lambda s: s["date"]):
            sd = pd.to_datetime(s["date"], unit="s", utc=True).tz_convert("America/New_York").tz_localize(None).normalize()
            row = b.index[b.date == sd]
            if len(row) and row[0] > 0:
                i = row[0]
                print(f"    split {s.get('splitRatio', '')} on {sd.date()}: export return {bps(r_us[i]):+.1f} bps · "
                      f"Yahoo adj {bps(r_y[i]):+.1f} bps · Yahoo unadjusted-looking jump would be ~{bps(s['denominator'] / s['numerator'] - 1):+.0f} bps")
        divs = events.get("dividends", {})
        print(f"    Yahoo dividends in range: {len(divs)}")
        # On ex-dividend dates a price-only series would trail Yahoo adjclose by about div / previous close.
        signed = (r_us - r_y).map(bps)
        ex_rows, gaps = [], []
        for dv in divs.values():
            dd = pd.to_datetime(dv["date"], unit="s", utc=True).tz_convert("America/New_York").tz_localize(None).normalize()
            row = b.index[b.date == dd]
            if len(row) and row[0] > 0:
                i = row[0]
                ex_rows.append(i)
                gaps.append((signed[i], bps(dv["amount"] / b.y_close[i - 1])))
        if gaps:
            s, y = np.array(gaps).T
            print(f"    on {len(gaps)} ex-dividend dates: signed diff export−Yahoo median {np.median(s):+.4f} bps · "
                  f"max |diff| {np.abs(s).max():.4f} bps · dividend yield that day median {np.median(y):.4f} bps "
                  f"(if dividends were missing the diff would be about −yield)")
        other = signed.drop(index=ex_rows).iloc[1:]
        big = other.abs() > 1
        nxt = other.shift(-1)
        rev = big & (np.sign(nxt) == -np.sign(other)) & (nxt.abs() > 0.5 * other.abs())
        print(f"    non-ex-dividend days > 1 bps: {int(big.sum())} · of which reversed next day (single-close mismatch): "
              f"{int(rev.sum())} · net signed sum over all days {other.sum():+.2f} bps")
        by_year = big.groupby(b.date.dt.year).sum()
        print("    days > 1 bps by year: " + " ".join(f"{yr}:{int(n)}" for yr, n in by_year.items() if n))


def anomalies(export: Path, df: pd.DataFrame) -> None:
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "prices.csv.gz").write_bytes((export / "prices.csv.gz").read_bytes())
        memb = pd.DataFrame({"asset_id": sorted(df.asset_id.unique()), "gics_sector": "TEMP",
                             "start_date": str(df.date.min().date()), "end_date": ""})
        memb.to_csv(Path(d) / "membership.csv", index=False)
        print("== check_price_anomalies.py with a TEMPORARY membership (all assets, whole period, one sector)")
        out = subprocess.run([sys.executable, str(VAULT / "scripts" / "check_price_anomalies.py"), "--data-dir", d],
                             capture_output=True, text=True)
        print(out.stdout.rstrip())
        if out.returncode:
            print(out.stderr.rstrip())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("export_dir", type=Path)
    ap.add_argument("--yahoo", action="store_true")
    ap.add_argument("--anomalies", action="store_true")
    args = ap.parse_args()
    df = file_checks(args.export_dir)
    if args.yahoo:
        yahoo_checks(df)
    if args.anomalies:
        anomalies(args.export_dir, df)
    return 0


if __name__ == "__main__":
    sys.exit(main())
