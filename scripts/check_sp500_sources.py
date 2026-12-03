"""Check free data sources for the S&P 500 point-in-time universe of H-001 / statarb-research protocol v1.

Read-only audit: downloads public files into `data/source_checks/` (gitignored), prints counts, and never
touches prices used for any backtest, so running it is not a trial.

Checks:
  membership  fja05680/sp500 (Farrell): spells overlapping a window, tickers, removals, multi-spell tickers,
              consistency of `sp500_ticker_start_end.csv` vs the point-in-time file at every year end
  wikipedia   old revisions of "List of S&P 500 companies": does the first table carry GICS sector and a CIK column
  tiingo      Tiingo `supported_tickers.csv` (public, no key): do ticker date ranges cover each removed spell
              (ticker match only; no prices downloaded, so this is an upper bound on usable coverage)

Usage:
  uv run python scripts/check_sp500_sources.py all
  uv run python scripts/check_sp500_sources.py membership --farrell-ref <commit sha>
  uv run python scripts/check_sp500_sources.py tiingo --offline   # reuse files already downloaded

Every run prints the Farrell commit, the sha256 of each input file and the download date, so a number quoted in the
vault can be traced back to the exact inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.parse
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
OUT = VAULT / "data" / "source_checks"
UA = {"User-Agent": "research-client/0.1 (data source audit)"}
FARRELL_REPO = "fja05680/sp500"
FARRELL_FILES = [
    "sp500_ticker_start_end.csv",
    "S&P 500 Historical Components & Changes (Updated).csv",
    "sp500.csv",
    "sp500_changes_since_2019.csv",
]
TIINGO_ZIP = "https://apimedia.tiingo.com/docs/tiingo/daily/supported_tickers.zip"
WIKI_TITLE = "List of S&P 500 companies"


def fetch(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        dest.write_bytes(r.read())
    return dest


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def provenance(p: Path) -> None:
    print(f"  input {p.relative_to(VAULT)}  sha256={sha(p)[:16]}…")


def farrell_latest_ref() -> str:
    url = f"https://api.github.com/repos/{FARRELL_REPO}/commits/master"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)["sha"]


def load_farrell(ref: str | None, offline: bool) -> tuple[Path, str]:
    d = OUT / "farrell"
    ref_file = d / "REF"
    if offline:
        return d, ref_file.read_text().strip()
    ref = ref or farrell_latest_ref()
    for f in FARRELL_FILES:
        url = f"https://raw.githubusercontent.com/{FARRELL_REPO}/{ref}/{urllib.parse.quote(f)}"
        fetch(url, d / f)
    ref_file.write_text(ref + "\n")
    return d, ref


def window_spells(se: pd.DataFrame, lo: pd.Timestamp, hi: pd.Timestamp) -> pd.DataFrame:
    return se[(se.start_date <= hi) & (se.end_date.isna() | (se.end_date >= lo))].copy()


def check_membership(args) -> None:
    d, ref = load_farrell(args.farrell_ref, args.offline)
    print(f"== membership · {FARRELL_REPO}@{ref[:12]}")
    for f in FARRELL_FILES:
        provenance(d / f)
    lo, hi = pd.Timestamp(args.start), pd.Timestamp(args.end)
    se = pd.read_csv(d / "sp500_ticker_start_end.csv", parse_dates=["start_date", "end_date"])
    ov = window_spells(se, lo, hi)
    multi = ov.ticker.value_counts()
    multi = multi[multi > 1]
    print(f"  window {lo.date()}..{hi.date()}")
    print(f"  spells overlapping window: {len(ov)} · unique tickers: {ov.ticker.nunique()}")
    print(f"  spells ending before {hi.date()}: {int((ov.end_date < hi).sum())}")
    print(f"  tickers with >1 spell in window: {len(multi)} {sorted(multi.index)}")

    pit = pd.read_csv(d / "S&P 500 Historical Components & Changes (Updated).csv", parse_dates=["date"])
    pit["n"] = pit.tickers.str.split(",").str.len()
    w = pit[(pit.date >= lo) & (pit.date <= hi)]
    print(f"  point-in-time file: {pit.date.min().date()}..{pit.date.max().date()} · "
          f"members per date in window min {w.n.min()} median {w.n.median():.0f} max {w.n.max()}")

    mism = 0
    for dt in pd.date_range(lo, hi, freq="YE"):
        a = set(pit[pit.date <= dt].iloc[-1].tickers.split(","))
        b = set(se[(se.start_date <= dt) & (se.end_date.isna() | (se.end_date > dt))].ticker)
        if a != b:
            mism += 1
            print(f"    {dt.date()} PIT-only {sorted(a - b)[:8]} start/end-only {sorted(b - a)[:8]}")
    print(f"  year-end mismatches between the two files: {mism}")

    cur = pd.read_csv(d / "sp500.csv")
    print(f"  current sp500.csv: {len(cur)} rows · with CIK {int(cur.CIK.notna().sum())} · "
          f"with GICS Sector {int(cur['GICS Sector'].notna().sum())}")
    print(f"  window tickers absent from current sp500.csv (need sector/CIK elsewhere): "
          f"{len(set(ov.ticker) - set(cur.Symbol))}")


def wiki_revision(ts: str) -> dict:
    params = {"action": "query", "prop": "revisions", "titles": WIKI_TITLE, "rvlimit": 1,
              "rvstart": ts + "T00:00:00Z", "rvdir": "older", "rvprop": "ids|timestamp|content",
              "rvslots": "main", "format": "json"}
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        page = next(iter(json.load(r)["query"]["pages"].values()))
    return page["revisions"][0]


def check_wikipedia(args) -> None:
    print(f"== wikipedia · {WIKI_TITLE}")
    for year in range(args.wiki_from, args.wiki_to + 1, args.wiki_step):
        rev = wiki_revision(f"{year}-06-30")
        txt = rev["slots"]["main"]["*"]
        m = re.search(r"\{\|[^\n]*wikitable.*?\n(.*?)\n\|-", txt, re.S)
        header = re.sub(r"\s+", " ", m.group(1)) if m else ""
        numeric_cik = len(re.findall(r"CIK=0*\d{3,}", txt, re.I)) + len(re.findall(r"\|\|\s*0*\d{4,10}\s*(?:\|\||\n)", txt))
        print(f"  {year}-06-30 → rev {rev['revid']} ({rev['timestamp'][:10]}) · "
              f"GICS column: {'GICS' in header} · CIK column in header: {'CIK' in header} · "
              f"numeric CIK-like cells: {numeric_cik}")


def check_tiingo(args) -> None:
    d, ref = load_farrell(args.farrell_ref, args.offline or args.reuse_farrell)
    zpath = OUT / "tiingo" / "supported_tickers.zip"
    if not args.offline:
        fetch(TIINGO_ZIP, zpath)
        (OUT / "tiingo" / "DOWNLOADED").write_text(date.today().isoformat() + "\n")
    print(f"== tiingo · supported_tickers downloaded {(OUT / 'tiingo' / 'DOWNLOADED').read_text().strip()} "
          f"· membership from {FARRELL_REPO}@{ref[:12]}")
    provenance(zpath)
    with zipfile.ZipFile(zpath) as z:
        with z.open("supported_tickers.csv") as f:
            t = pd.read_csv(f, dtype=str)
    us = t[t.priceCurrency.eq("USD") & t.assetType.isin(["Stock", "ETF"])].copy()
    for c in ("startDate", "endDate"):
        us[c] = pd.to_datetime(us[c], errors="coerce")
    us["key"] = us.ticker.str.upper().str.replace(".", "-", regex=False)

    lo, hi = pd.Timestamp(args.start), pd.Timestamp(args.end)
    se = pd.read_csv(d / "sp500_ticker_start_end.csv", parse_dates=["start_date", "end_date"])
    gone = window_spells(se, lo, hi)
    gone = gone[gone.end_date < hi].copy()
    gone["key"] = gone.ticker.str.upper().str.replace(".", "-", regex=False)
    slack = pd.Timedelta(days=args.slack_days)

    def status(r) -> str:
        m = us[us.key == r.key]
        if m.empty:
            return "no-ticker"
        s0 = max(r.start_date, lo)
        covers = (m.startDate <= s0 + slack) & (m.endDate >= r.end_date - slack)
        return "dates-cover-spell" if covers.any() else "ticker-but-dates-dont-cover"

    gone["status"] = gone.apply(status, axis=1)
    print(f"  removed spells in window: {len(gone)} (date slack ±{args.slack_days} days)")
    for k, v in gone.status.value_counts().items():
        print(f"    {k}: {v}")
    for k in ("no-ticker", "ticker-but-dates-dont-cover"):
        print(f"  {k}: {sorted(gone[gone.status == k].ticker.unique())}")
    if args.show:
        for tk in args.show:
            rows = us[us.key.str.fullmatch(rf"{re.escape(tk)}(-.*)?")]
            print(f"  {tk}: {rows[['ticker', 'exchange', 'startDate', 'endDate']].to_dict('records')}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("check", choices=["membership", "wikipedia", "tiingo", "all"])
    p.add_argument("--start", default="2009-01-01")
    p.add_argument("--end", default="2025-12-31")
    p.add_argument("--farrell-ref", help="commit sha of fja05680/sp500 (default: latest master, recorded in output)")
    p.add_argument("--offline", action="store_true", help="reuse files in data/source_checks/ without downloading")
    p.add_argument("--wiki-from", type=int, default=2009)
    p.add_argument("--wiki-to", type=int, default=2019)
    p.add_argument("--wiki-step", type=int, default=2)
    p.add_argument("--slack-days", type=int, default=10)
    p.add_argument("--show", nargs="*", default=["EP", "CEG", "DELL", "Q"], help="tickers to print Tiingo rows for")
    args = p.parse_args()
    args.reuse_farrell = False
    if args.check in ("membership", "all"):
        check_membership(args)
        args.reuse_farrell = True
    if args.check in ("wikipedia", "all"):
        check_wikipedia(args)
    if args.check in ("tiingo", "all"):
        check_tiingo(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
