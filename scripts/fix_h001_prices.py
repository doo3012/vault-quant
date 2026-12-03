"""Apply the vault's decisions on bad price rows to the code-side export for H-001 (pre-trial data check, protocol v1 ข้อ 2).

Input:  data/usmart_sp500/prices_source.csv.gz  (the file received from the code repo, kept unchanged)
Rules:  scripts/h001_price_fixes.csv            (one row per decision, with reason)
Output: data/usmart_sp500/prices.csv.gz         (what test_h001_hedge_ratio.py reads)
        data/usmart_sp500/MANIFEST_price_fixes.txt

Actions:
  rescale_from  multiply adj_close and adj_open of every row from `date` on by k, divide volume by k, so the return on
                `date` equals Yahoo's adjusted-close return that day (all later daily returns are unchanged)
  rescale_day   same, for the single row on `date` (the following day's return then follows from the fixed row)
  drop_before   delete the asset's rows before `date` (rows of another company that used the ticker)

Yahoo returns come from the chart endpoint cache used by scripts/check_price_export.py (data/source_checks/yahoo/).
Uses prices only, never strategy returns, so it is not a trial. Every run prints k, the returns before/after and sha256.

Usage:
  uv run python scripts/fix_h001_prices.py
"""
from __future__ import annotations

import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
DATA = VAULT / "data" / "usmart_sp500"
SRC = DATA / "prices_source.csv.gz"
RULES = VAULT / "scripts" / "h001_price_fixes.csv"
sys.path.insert(0, str(VAULT / "scripts"))
import check_price_export as cpe  # noqa: E402


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    if not SRC.is_file():
        raise SystemExit(f"ไม่มี {SRC.relative_to(VAULT)} (ไฟล์ที่ได้จากฝั่งโค้ด ให้ตั้งชื่อนี้ก่อนรัน)")
    df = pd.read_csv(SRC, dtype={"asset_id": str, "ticker": str})
    df["date"] = pd.to_datetime(df["date"])
    rules = pd.read_csv(RULES, dtype=str)
    lines = [f"MANIFEST · price fixes for H-001 (scripts/fix_h001_prices.py)",
             f"generated_at_utc: {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%S}",
             f"source: {SRC.name} sha256 {sha(SRC)} · rows {len(df)} · assets {df.asset_id.nunique()}",
             f"rules: {RULES.name} sha256 {sha(RULES)[:16]}…"]
    for r in rules.itertuples():
        d = pd.Timestamp(r.date)
        sel = df.asset_id == r.asset_id
        g = df[sel].sort_values("date")
        if g.empty:
            raise SystemExit(f"{r.ticker}: ไม่มี asset_id {r.asset_id} ในไฟล์")
        if r.action == "drop_before":
            n = int((sel & (df.date < d)).sum())
            df = df[~(sel & (df.date < d))]
            lines.append(f"{r.ticker} {r.asset_id}: drop_before {r.date} · removed {n} rows")
            continue
        prev = g[g.date < d].iloc[-1]
        row = g[g.date == d].iloc[0]
        y, _, ypath = cpe.yahoo(r.ticker, g.date.min(), g.date.max())
        y = y.set_index("date")["y_adj"]
        ry = float(y.loc[d] / y.loc[prev.date] - 1.0)
        k = float(prev.adj_close * (1.0 + ry) / row.adj_close)
        mask = sel & ((df.date >= d) if r.action == "rescale_from" else (df.date == d))
        before = float(row.adj_close / prev.adj_close - 1.0)
        df.loc[mask, ["adj_close", "adj_open"]] *= k
        df.loc[mask, "volume"] /= k
        lines.append(f"{r.ticker} {r.asset_id}: {r.action} {r.date} · rows {int(mask.sum())} · k {k:.6f} · "
                     f"return that day {before:+.6f} -> {ry:+.6f} (Yahoo {ypath.name} sha256 {sha(ypath)[:16]}…)")
    df = df.sort_values(["date", "asset_id"])
    df["adj_close"] = df["adj_close"].round(6)
    df["adj_open"] = df["adj_open"].round(6)
    out = DATA / "prices.csv.gz"
    df.assign(date=df.date.dt.strftime("%Y-%m-%d")).to_csv(out, index=False, compression={"method": "gzip", "mtime": 0})
    lines.append(f"output: {out.name} sha256 {sha(out)} · rows {len(df)} · assets {df.asset_id.nunique()}")
    (DATA / "MANIFEST_price_fixes.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
