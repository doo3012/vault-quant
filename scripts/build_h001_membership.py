"""Build membership.csv.gz for H-001 in the vault (S&P 500 point-in-time, month-end, GICS sector as known then).

Decided 2026-12-03: the vault builds membership (spec articles/h001-data-export-spec.md, deviations D-3 and D-5 of H-001).

Inputs (downloaded into data/source_checks/, gitignored; every run prints commit, revision ids and sha256):
  membership  fja05680/sp500 point-in-time file at a pinned commit (default a2430f2af0c7, the one checked 2026-12-03).
              Members of month m = the latest row dated on or before the last calendar day of m.
  sector      Wikipedia "List of S&P 500 companies": for each month, the latest revision on or before month-end whose first
              table parses to >= MIN_ROWS rows (D-5). Rows give ticker -> GICS sector, and CIK from 2015 on.
  CIK         (1) CIK printed in those revisions during the spell, (2) the code repo's asset_map.csv for spells still
              open at the end. A spell = consecutive member months of one ticker.

Rules:
  asset_id    "CIK" + 10-digit CIK, like the code repo. If two tickers with the same CIK are members in the same month, each
              of those spells gets "-<ticker>" (share classes). Spells with no CIK found get "NOCIK-<ticker>-<YYYYMM of start>"
              and are listed, so they stay unique and visible; they still need a CIK before prices can be fetched.
  gics_sector the sector printed in that month's revision; spelling normalised (case/whitespace) only. If the ticker is
              missing from that revision: the asset's latest earlier sector, else its first later one (D-5); both counted.
  Never empty: the test script turns an empty sector into the string "nan".

Outputs (data/usmart_sp500/, gitignored):
  membership.csv.gz            month, asset_id, gics_sector  (month = YYYY-MM)
  membership_assets.csv        one row per spell: ticker, first/last month, asset_id, cik, cik_source, months
  MANIFEST_membership.txt      inputs, counts, fallbacks

Reads a source list only, no prices or returns, so it is not a trial.

Usage:
  uv run python scripts/build_h001_membership.py [--asset-map <code repo>/data/h001_export/asset_map.csv] [--offline]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
SRC = VAULT / "data" / "source_checks"
OUT = VAULT / "data" / "usmart_sp500"
FARRELL_REPO = "fja05680/sp500"
FARRELL_REF = "a2430f2af0c79ddf0748e91de11bdeb1616ab5a7"
PIT_FILE = "S&P 500 Historical Components & Changes (Updated).csv"
WIKI_TITLE = "List of S&P 500 companies"
UA = {"User-Agent": "research-client/0.1 (vault membership build)"}
START, END = pd.Period("2008-08", "M"), pd.Period("2025-12", "M")
MIN_ROWS = 450


# ---------------------------------------------------------------- inputs
def fetch(url: str, tries: int = 6) -> bytes:
    """GET with polite pacing; on HTTP 429/5xx wait (Retry-After or exponential backoff) and retry."""
    import urllib.error
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                data = r.read()
            time.sleep(1.0)
            return data
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500 or k == tries - 1:
                raise
            wait = float(e.headers.get("Retry-After") or 0) or 5 * 2 ** k
            print(f"  HTTP {e.code}, waiting {wait:.0f}s", file=sys.stderr)
            time.sleep(min(wait, 120))
    raise RuntimeError("unreachable")


def farrell_pit(offline: bool) -> tuple[pd.DataFrame, Path]:
    path = SRC / "farrell" / f"{FARRELL_REF[:12]}-{PIT_FILE}"
    if not path.is_file():
        if offline:
            raise SystemExit(f"ไม่มี {path} (รันโดยไม่ใส่ --offline)")
        path.parent.mkdir(parents=True, exist_ok=True)
        url = f"https://raw.githubusercontent.com/{FARRELL_REPO}/{FARRELL_REF}/{urllib.parse.quote(PIT_FILE)}"
        path.write_bytes(fetch(url))
    df = pd.read_csv(path, parse_dates=["date"])
    return df, path


API = "https://en.wikipedia.org/w/api.php?"
_ALL_REVS: list[dict] | None = None


def all_revisions(offline: bool) -> list[dict]:
    """Every revision id + timestamp of the page from START−1 month to END+1 month, oldest first (one cached list,
    fetched 500 per request instead of one request per month)."""
    global _ALL_REVS
    if _ALL_REVS is not None:
        return _ALL_REVS
    path = SRC / "wikipedia" / f"revisions-{START - 1}-{END + 1}.json"
    if not path.is_file():
        if offline:
            raise SystemExit(f"ไม่มี {path} (รันโดยไม่ใส่ --offline)")
        revs, cont = [], {}
        while True:
            params = {"action": "query", "prop": "revisions", "titles": WIKI_TITLE, "rvlimit": 500, "rvdir": "newer",
                      "rvstart": f"{(START - 1).start_time:%Y-%m-%d}T00:00:00Z",
                      "rvend": f"{(END + 1).end_time:%Y-%m-%d}T23:59:59Z", "rvprop": "ids|timestamp",
                      "format": "json", **cont}
            data = json.loads(fetch(API + urllib.parse.urlencode(params)))
            revs += next(iter(data["query"]["pages"].values())).get("revisions", [])
            if "continue" not in data:
                break
            cont = data["continue"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(revs))
    _ALL_REVS = json.loads(path.read_text())
    return _ALL_REVS


def wiki_revisions(month_end: pd.Timestamp, offline: bool, limit: int = 8) -> list[dict]:
    """Latest `limit` revisions on or before the end of month_end's day, newest first."""
    cutoff = f"{month_end:%Y-%m-%d}T23:59:59Z"
    older = [r for r in all_revisions(offline) if r["timestamp"] <= cutoff]
    return older[::-1][:limit]


def prefetch_content(revids: list[int], offline: bool, batch: int = 10) -> None:
    """Fetch and cache wikitext of many revisions, `batch` per request."""
    todo = [r for r in dict.fromkeys(revids) if not (SRC / "wikipedia" / "rev" / f"{r}.wiki").is_file()]
    if todo and offline:
        raise SystemExit(f"ไม่มีเนื้อหา revision {len(todo)} ตัว (รันโดยไม่ใส่ --offline)")
    for i in range(0, len(todo), batch):
        ids = todo[i:i + batch]
        params = {"action": "query", "prop": "revisions", "revids": "|".join(map(str, ids)), "rvprop": "ids|content",
                  "rvslots": "main", "format": "json"}
        data = json.loads(fetch(API + urllib.parse.urlencode(params)))
        for rev in next(iter(data["query"]["pages"].values()))["revisions"]:
            p = SRC / "wikipedia" / "rev" / f"{rev['revid']}.wiki"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(rev["slots"]["main"]["*"], encoding="utf-8")
        print(f"  cached revisions {min(i + batch, len(todo))}/{len(todo)}", file=sys.stderr)


def wiki_content(revid: int, offline: bool) -> str:
    path = SRC / "wikipedia" / "rev" / f"{revid}.wiki"
    if not path.is_file():
        prefetch_content([revid], offline)
    return path.read_text(encoding="utf-8")


# ---------------------------------------------------------------- wikitext parsing
LINK = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]")
TICKER_TPL = re.compile(r"\{\{\s*(?:[A-Za-z]*(?:Symbol|symbol)|[Nn][Yy][Ss][Ee]|[Nn]asdaq|NASDAQ|BZX link|[A-Za-z]+ link)[^|}]*\|\s*([A-Za-z0-9.\-]+)")
EXT_LINK = re.compile(r"\[https?://\S+\s+([A-Za-z0-9.\-]+)\]")


def clean(cell: str) -> str:
    cell = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", cell, flags=re.S)
    cell = re.sub(r"<[^>]+>", "", cell)
    if re.match(r"^\s*[a-z\-]+\s*=\s*\"[^\"]*\"\s*\|", cell):  # cell attributes: style="..." | value
        cell = cell.split("|", 1)[1]
    cell = LINK.sub(r"\1", cell)
    cell = re.sub(r"\{\{[^}]*\}\}", "", cell)
    return re.sub(r"\s+", " ", cell).strip()


def norm_ticker(t: str) -> str:
    return t.strip().upper().replace("-", ".")


def key(t: str) -> str:
    """Match key: Wikipedia writes some class tickers without the dot (BRKB, BFB) where Farrell has BRK.B, BF.B."""
    return norm_ticker(t).replace(".", "")


def parse_table(text: str) -> tuple[list[dict], dict]:
    m = re.search(r"\{\|[^\n]*wikitable.*?\n\|\}", text, re.S)
    if not m:
        return [], {}
    table = m.group(0)
    blocks = re.split(r"\n\|-[^\n]*", table)
    header_cells: list[str] = []
    rows = []
    for b in blocks:
        lines = [ln for ln in b.split("\n") if ln.strip()]
        if any(ln.lstrip().startswith("!") for ln in lines) and not header_cells:
            for ln in lines:
                if ln.lstrip().startswith("!"):
                    header_cells += [clean(c) for c in re.split(r"!!|\|\|", ln.lstrip()[1:])]
            continue
        cells: list[str] = []
        for ln in lines:
            s = ln.lstrip()
            if s.startswith("{|") or s.startswith("|}") or s.startswith("|+"):
                continue
            if s.startswith("|"):
                cells += re.split(r"\|\|", s[1:])
            elif cells:
                cells[-1] += " " + s
        if cells:
            rows.append(cells)
    low = [h.lower() for h in header_cells]
    col = {
        "ticker": next((i for i, h in enumerate(low) if "symbol" in h or "ticker" in h), 0),
        "sector": next((i for i, h in enumerate(low) if "sector" in h and "sub" not in h), None),
        "cik": next((i for i, h in enumerate(low) if "cik" in h or "central index key" in h), None),
        "name": next((i for i, h in enumerate(low) if "security" in h or "company" in h), 1),
    }
    out = []
    for cells in rows:
        if col["sector"] is None or len(cells) <= col["sector"]:
            continue
        raw_t = cells[col["ticker"]]
        t = TICKER_TPL.search(raw_t) or EXT_LINK.search(raw_t)
        ticker = norm_ticker(t.group(1) if t else clean(raw_t))
        if not re.fullmatch(r"[A-Z0-9.]{1,8}", ticker):
            continue
        sector = clean(cells[col["sector"]])
        cik = None
        if col["cik"] is not None and len(cells) > col["cik"]:
            d = re.sub(r"\D", "", clean(cells[col["cik"]]))
            cik = d.zfill(10) if d else None
        name = clean(cells[col["name"]]) if len(cells) > col["name"] else ""
        out.append({"ticker": ticker, "sector": sector, "cik": cik, "name": name})
    return out, col


# Spelling fixes only (D-5 allows fixing spelling, never moving a stock to another sector). Each entry was seen in a
# revision next to the standard spelling in the same table.
SPELLING = {"Communications Services": "Communication Services",
            "Telecommunication Services": "Telecommunications Services"}
KNOWN_SECTORS = {"Consumer Discretionary", "Consumer Staples", "Energy", "Financials", "Health Care", "Industrials",
                 "Information Technology", "Materials", "Telecommunications Services", "Utilities", "Real Estate",
                 "Communication Services"}
spelling_fixed: Counter = Counter()


def norm_sector(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    s = " ".join(w if w.lower() == "and" else w[:1].upper() + w[1:].lower() for w in s.split(" ")).replace(" And ", " and ")
    if s in SPELLING:
        spelling_fixed[(s, SPELLING[s])] += 1
        s = SPELLING[s]
    return s


# ---------------------------------------------------------------- build
def month_members(pit: pd.DataFrame) -> dict[pd.Period, list[str]]:
    pit = pit.sort_values("date")
    out = {}
    for m in pd.period_range(START, END, freq="M"):
        rows = pit[pit.date <= m.end_time]
        out[m] = sorted({norm_ticker(t) for t in rows.iloc[-1].tickers.split(",")})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--asset-map", type=Path, help="code repo asset_map.csv (symbol, asset_id, cik) for current members")
    ap.add_argument("--offline", action="store_true", help="use cached inputs only")
    args = ap.parse_args()

    pit, pit_path = farrell_pit(args.offline)
    members = month_members(pit)

    # month -> parsed Wikipedia rows
    wiki: dict[pd.Period, dict[str, dict]] = {}
    used_rev: dict[pd.Period, tuple[int, str, int, int]] = {}
    # one batched download of the newest revision before each month-end (older ones only if that one fails to parse)
    prefetch_content([wiki_revisions(m.end_time.normalize(), args.offline)[0]["revid"] for m in members], args.offline)
    for m in members:
        revs = wiki_revisions(m.end_time.normalize(), args.offline)
        for k, r in enumerate(revs):
            rows, col = parse_table(wiki_content(r["revid"], args.offline))
            if len(rows) >= MIN_ROWS:
                wiki[m] = {key(row["ticker"]): row for row in rows}
                used_rev[m] = (r["revid"], r["timestamp"], len(rows), k)
                break
        else:
            raise SystemExit(f"{m}: ไม่มี revision ใดใน {len(revs)} ตัวล่าสุดที่ parse ได้ ≥ {MIN_ROWS} แถว")

    # spells: consecutive member months of one ticker
    spells = []  # dict(ticker, months[list])
    open_spell: dict[str, dict] = {}
    months = list(members)
    for i, m in enumerate(months):
        cur = set(members[m])
        for t in list(open_spell):
            if t not in cur:
                spells.append(open_spell.pop(t))
        for t in cur:
            open_spell.setdefault(t, {"ticker": t, "months": []})["months"].append(m)
    spells.extend(open_spell.values())

    # ---- exclusions confirmed in scripts/h001_membership_exclusions.csv (dropped, listed in MANIFEST) -----------------
    excl_path = VAULT / "scripts" / "h001_membership_exclusions.csv"
    excluded = []
    if excl_path.is_file():
        for e in pd.read_csv(excl_path, dtype=str).itertuples():
            lo, hi = pd.Period(e.first_month, "M"), pd.Period(e.last_month, "M")
            for s in spells:
                if s["ticker"] == norm_ticker(e.farrell_ticker):
                    drop = [m for m in s["months"] if lo <= m <= hi]
                    if drop:
                        s["months"] = [m for m in s["months"] if not lo <= m <= hi]
                        excluded.append((e.farrell_ticker, e.first_month, e.last_month, len(drop), e.reason))
        spells = [s for s in spells if s["months"]]

    # ---- CIK for Wikipedia rows that do not print one (tables before 2015) ----------------------------------------
    # Runs of one Wikipedia ticker in consecutive months; a run without a printed CIK gets the CIK found with SEC data
    # by scripts/sec_name_to_cik.py (status auto) or confirmed in scripts/h001_cik_review.csv.
    cand_path = SRC / "sec" / "name_cik_candidates.csv"
    review_path = VAULT / "scripts" / "h001_cik_review.csv"
    run_cik: dict[tuple[str, str], tuple[str, str]] = {}
    if cand_path.is_file():
        c = pd.read_csv(cand_path, dtype=str)
        for r in c[c.status == "auto"].itertuples():
            run_cik[(key(r.ticker), r.first_month)] = (r.cik, "sec name match (auto)")
    if review_path.is_file():
        for r in pd.read_csv(review_path, dtype=str).itertuples():
            run_cik[(key(r.ticker), r.first_month)] = (r.cik, "sec name match (review file)")
    wruns, open_r = [], {}
    for m in months:
        for k in list(open_r):
            if k not in wiki[m]:
                wruns.append(open_r.pop(k))
        for k in wiki[m]:
            open_r.setdefault(k, {"k": k, "ms": []})["ms"].append(m)
    wruns += open_r.values()
    filled_rows = carried_rows = 0
    run_conflicts = []
    for r in wruns:
        printed = Counter(wiki[m][r["k"]]["cik"] for m in r["ms"] if wiki[m][r["k"]]["cik"])
        if printed:
            # same ticker in consecutive tables: carry the CIK printed in later rows back to rows printed before 2015
            run_c = printed.most_common(1)[0][0]
            if len(printed) > 1:
                run_conflicts.append((r["k"], f"{r['ms'][0]:%Y-%m}", dict(printed)))
            for m in r["ms"]:
                if not wiki[m][r["k"]]["cik"]:
                    wiki[m][r["k"]]["cik"], wiki[m][r["k"]]["cik_src"] = run_c, "same Wikipedia ticker run"
                    carried_rows += 1
            continue
        hit = run_cik.get((r["k"], f"{r['ms'][0]:%Y-%m}"))
        if hit:
            for m in r["ms"]:
                wiki[m][r["k"]]["cik"], wiki[m][r["k"]]["cik_src"] = hit
                filled_rows += 1

    # ---- CIK of each Farrell ticker that has no same-ticker row in some months ------------------------------------
    sec_now: dict[str, str] = {}
    tick_path = SRC / "sec" / "company_tickers.json"
    if not tick_path.is_file() and not args.offline:
        sys.path.insert(0, str(VAULT / "scripts"))
        import sec_name_to_cik
        tick_path.parent.mkdir(parents=True, exist_ok=True)
        tick_path.write_bytes(sec_name_to_cik.get("https://www.sec.gov/files/company_tickers.json"))
    if tick_path.is_file():
        for v in json.loads(tick_path.read_text()).values():
            sec_now[key(v["ticker"])] = str(v["cik_str"]).zfill(10)

    # match[(spell index, month)] = Wikipedia key used for that month
    match: dict[tuple[int, pd.Period], str] = {}
    claimed: dict[pd.Period, set] = defaultdict(set)
    # (a) ticker aliases confirmed in scripts/h001_ticker_alias_review.csv
    alias_path = VAULT / "scripts" / "h001_ticker_alias_review.csv"
    explicit = {}
    if alias_path.is_file():
        for r in pd.read_csv(alias_path, dtype=str).itertuples():
            explicit[(norm_ticker(r.farrell_ticker), r.first_month)] = key(r.wiki_ticker)
    explicit_used = Counter()
    for i, s in enumerate(spells):
        w = explicit.get((s["ticker"], f"{s['months'][0]:%Y-%m}"))
        if not w:
            continue
        for m in s["months"]:
            if w in wiki[m] and w not in claimed[m]:
                match[(i, m)] = w
                claimed[m].add(w)
                explicit_used[(s["ticker"], w)] += 1
    # (b) same ticker, unless the row's CIK disagrees with the CIK most of the spell's same-ticker rows carry
    #     (catches a ticker reused by another company, e.g. Farrell WM = Waste Management vs Wikipedia WM = WaMu in 2008)
    #     Only rejected when the row's CIK is the main CIK of ANOTHER Farrell spell, i.e. the row clearly belongs to a
    #     different listed company. A CIK change of the same company (new holding company) is kept.
    reused = []
    spell_main = {}
    for i, s in enumerate(spells):
        k = key(s["ticker"])
        v = Counter(wiki[m][k]["cik"] for m in s["months"] if k in wiki[m] and wiki[m][k]["cik"])
        spell_main[i] = v.most_common(1)[0][0] if v else None
    main_owner = defaultdict(set)
    for i, c in spell_main.items():
        if c:
            main_owner[c].add(i)
    for i, s in enumerate(spells):
        k = key(s["ticker"])
        cand = [m for m in s["months"] if (i, m) not in match and k in wiki[m] and k not in claimed[m]]
        main = spell_main[i]
        for m in cand:
            c = wiki[m][k]["cik"]
            others = [j for j in main_owner.get(c, set()) - {i} if m in spells[j]["months"]]
            if main and c and c != main and others:
                reused.append((s["ticker"], f"{m:%Y-%m}", wiki[m][k]["name"], c, main))
                continue
            match[(i, m)] = k
            claimed[m].add(k)
    links = Counter()
    for i, s in enumerate(spells):
        own = Counter(wiki[m][match[(i, m)]]["cik"] for m in s["months"]
                      if (i, m) in match and wiki[m][match[(i, m)]]["cik"])
        s_cik = own.most_common(1)[0][0] if own else sec_now.get(key(s["ticker"]))
        s["link_cik"] = s_cik
        if not s_cik:
            continue
        for m in s["months"]:
            if (i, m) in match:
                continue
            hits = [k for k, row in wiki[m].items() if row["cik"] == s_cik and k not in claimed[m]]
            if len(hits) == 1:
                match[(i, m)] = hits[0]
                claimed[m].add(hits[0])
                links[(s["ticker"], hits[0], "cik")] += 1

    # ---- no linking by month overlap: it paired unrelated companies (e.g. Amphenol with Ashland) -------------------
    # Spells with months still unmatched get their sector from other months of the same asset (D-5 fallback); the
    # unmatched counts are listed in MANIFEST so a reviewer can add a confirmed alias if one is missing.
    aliases, rejected = [], []
    for i, s in enumerate(spells):
        miss = [m for m in s["months"] if (i, m) not in match]
        if miss:
            rejected.append((s["ticker"], f"{s['months'][0]}..{s['months'][-1]}", len(miss), len(s["months"])))
    used = Counter((a[2], a[1]) for a in aliases)
    spell_index = {id(s): i for i, s in enumerate(spells)}

    def wrow(s: dict, m: pd.Period) -> dict | None:
        k = match.get((spell_index[id(s)], m))
        return wiki[m][k] if k else None

    amap = {}
    if args.asset_map:
        a = pd.read_csv(args.asset_map, dtype=str)
        amap = {norm_ticker(s): (aid, c) for s, aid, c in zip(a.symbol, a.asset_id, a.cik)}

    # CIK per spell
    conflicts = []
    for s in spells:
        votes = Counter(wrow(s, m)["cik"] for m in s["months"] if wrow(s, m) and wrow(s, m)["cik"])
        cik, src = None, ""
        if votes:
            cik, n = votes.most_common(1)[0]
            src = f"wikipedia ({n}/{sum(votes.values())} months)"
            if len(votes) > 1:
                conflicts.append((s["ticker"], s["months"][0], dict(votes)))
        if s["months"][-1] == END and s["ticker"] in amap:
            code_cik = amap[s["ticker"]][1]
            if cik and code_cik and cik != code_cik:
                conflicts.append((s["ticker"], s["months"][0], {"wikipedia": cik, "asset_map": code_cik}))
            cik = cik or code_cik
            src = src or "code asset_map"
        if not cik and s.get("link_cik"):
            cik, src = s["link_cik"], "sec current ticker map"
        s["cik"], s["cik_source"] = cik, src

    # asset_id with share-class suffix when one CIK has two member tickers in the same month
    by_cik_month = defaultdict(set)
    for s in spells:
        if s["cik"]:
            for m in s["months"]:
                by_cik_month[(s["cik"], m)].add(s["ticker"])
    for s in spells:
        if not s["cik"]:
            s["asset_id"] = f"NOCIK-{s['ticker']}-{s['months'][0]:%Y%m}"
        elif any(len(by_cik_month[(s["cik"], m)]) > 1 for m in s["months"]):
            s["asset_id"] = f"CIK{s['cik']}-{s['ticker']}"
        else:
            s["asset_id"] = f"CIK{s['cik']}"

    nxt = wiki_revisions((END + 1).end_time.normalize(), args.offline)[0]
    after_end = {key(r["ticker"]): r for r in parse_table(wiki_content(nxt["revid"], args.offline))[0]}

    # sector per (month, asset) with D-5 fallback
    rows, fb_prev, fb_next = [], 0, 0
    by_asset = defaultdict(list)
    for s in spells:
        for m in s["months"]:
            w = wrow(s, m)
            by_asset[s["asset_id"]].append([m, s["ticker"], norm_sector(w["sector"]) if w and w["sector"] else None])
    for aid, recs in by_asset.items():
        recs.sort()
        known = [r[2] for r in recs]
        for i, (m, t, sec) in enumerate(recs):
            if sec is None:
                prev = next((known[j] for j in range(i - 1, -1, -1) if known[j]), None)
                if prev:
                    sec, fb_prev = prev, fb_prev + 1
                else:
                    sec = next((known[j] for j in range(i + 1, len(recs)) if known[j]), None)
                    if sec is None:  # nothing later inside the window: use the first revision after END
                        r = after_end.get(key(t))
                        sec = norm_sector(r["sector"]) if r and r["sector"] else None
                    fb_next += 1
            rows.append((f"{m:%Y-%m}", aid, sec))
    memb = pd.DataFrame(rows, columns=["month", "asset_id", "gics_sector"]).sort_values(["month", "asset_id"])
    empty = memb.gics_sector.isna().sum()
    dup = memb.duplicated(["month", "asset_id"]).sum()

    OUT.mkdir(parents=True, exist_ok=True)
    if empty or dup:
        print(f"REFUSED: ช่อง sector ว่าง {empty} แถว · (month, asset_id) ซ้ำ {dup} แถว ไม่เขียนไฟล์")
        bad = memb[memb.gics_sector.isna()].groupby("asset_id").month.agg(["min", "max", "count"])
        print(bad.to_string())
        for r in rejected:
            print(f"  unmatched {r[0]} {r[1]}: {r[2]} of {r[3]} months")
        return 2
    memb_path = OUT / "membership.csv.gz"
    memb.to_csv(memb_path, index=False, compression={"method": "gzip", "mtime": 0})
    spell_df = pd.DataFrame([{"ticker": s["ticker"], "first_month": f"{s['months'][0]:%Y-%m}",
                              "last_month": f"{s['months'][-1]:%Y-%m}", "months": len(s["months"]),
                              "asset_id": s["asset_id"], "cik": s["cik"] or "", "cik_source": s["cik_source"]}
                             for s in spells]).sort_values(["first_month", "ticker"])
    spell_path = OUT / "membership_assets.csv"
    spell_df.to_csv(spell_path, index=False)

    nocik = spell_df[spell_df.cik == ""]
    sectors = memb.groupby(memb.month.str[:4]).gics_sector.agg(lambda s: sorted(set(s)))
    revs_used = sorted({v[0] for v in used_rev.values()})
    skipped = sum(1 for v in used_rev.values() if v[3] > 0)
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    lines = [
        "MANIFEST · membership.csv.gz สำหรับ H-001 (สร้างใน vault ด้วย scripts/build_h001_membership.py)",
        f"generated_at_utc: {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%S}",
        f"period: {START}..{END} · rows: {len(memb)} · assets: {memb.asset_id.nunique()} · spells: {len(spell_df)}",
        f"members per month: min {memb.groupby('month').size().min()} · max {memb.groupby('month').size().max()}",
        f"membership source: {FARRELL_REPO}@{FARRELL_REF[:12]} · {pit_path.name} sha256 {sha(pit_path)[:16]}…",
        f"sector source: Wikipedia '{WIKI_TITLE}' · {len(revs_used)} distinct revisions · "
        f"months that skipped a newer revision with < {MIN_ROWS} rows: {skipped}",
        f"sector fallback (D-5): from an earlier month {fb_prev} · from a later month {fb_next}",
        f"CIK: wikipedia {int(spell_df.cik_source.str.startswith('wikipedia').sum())} spells · "
        f"code asset_map only {int((spell_df.cik_source == 'code asset_map').sum())} · none {len(nocik)}",
        f"asset_map input: {args.asset_map} sha256 {sha(args.asset_map)[:16]}…" if args.asset_map else "asset_map input: -",
        f"sector spelling fixes (member-months): {dict((f'{a} -> {b}', n) for (a, b), n in spelling_fixed.items()) or '-'}",
        f"sector labels outside the known list: {sorted(set(memb.gics_sector) - KNOWN_SECTORS) or '-'}",
        f"first revision after the window (later fallback only): {nxt['revid']} ({nxt['timestamp']})",
        f"Wikipedia rows given a CIK: carried within a ticker run {carried_rows} · from SEC name matching {filled_rows} "
        f"(auto + {review_path.name})",
        f"Wikipedia ticker runs printing more than one CIK ({len(run_conflicts)}): "
        + ("; ".join(f"{k} from {m} {v}" for k, m, v in run_conflicts) or "-"),
        f"excluded member-months ({len(excluded)} entries, {excl_path.name}):",
        *[f"  {e[0]} {e[1]}..{e[2]}: {e[3]} months · {e[4]}" for e in excluded],
        f"Farrell ticker -> Wikipedia ticker from {alias_path.name} ({len(explicit_used)} pairs, member-months "
        f"{sum(explicit_used.values())}):",
        *[f"  {a} -> {b}: {n} months" for (a, b), n in sorted(explicit_used.items())],
        f"same-ticker rows rejected because the row CIK differs from the spell's main CIK ({len(reused)}):",
        *[f"  {r[0]} {r[1]}: Wikipedia '{r[2]}' CIK {r[3]} vs {r[4]}" for r in reused],
        f"Farrell ticker -> other Wikipedia ticker linked by CIK ({len(links)} pairs, member-months {sum(links.values())}):",
        *[f"  {a} -> {b}: {n} months" for (a, b, _), n in sorted(links.items())],
        f"spells with member-months that have no Wikipedia row of their own ({len(rejected)}, member-months "
        f"{sum(r[2] for r in rejected)}; sector from other months of the same asset):",
        *[f"  {r[0]} {r[1]}: {r[2]} of {r[3]} months" for r in sorted(rejected, key=lambda r: -r[2])],
        f"CIK conflicts: {len(conflicts)}",
        *[f"  {t} from {m}: {v}" for t, m, v in conflicts],
        f"spells without CIK ({len(nocik)}, member months {int(nocik.months.sum())}):",
        *[f"  {r.ticker} {r.first_month}..{r.last_month}" for r in nocik.itertuples()],
        "sector labels by year:",
        *[f"  {y}: {', '.join(v)}" for y, v in sectors.items()],
        "sha256:",
        f"  membership.csv.gz: {sha(memb_path)}",
        f"  membership_assets.csv: {sha(spell_path)}",
        "month -> revision used:",
        *[f"  {m}: {v[0]} ({v[1]}) rows {v[2]}" for m, v in sorted(used_rev.items())],
    ]
    (OUT / "MANIFEST_membership.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:lines.index("sha256:")]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
