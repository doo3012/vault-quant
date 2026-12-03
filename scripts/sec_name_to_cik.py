"""Propose and verify SEC CIKs for S&P 500 tickers that left Wikipedia's list before the table printed CIKs (2015).

Used by scripts/build_h001_membership.py (H-001, option 1 chosen 2026-12-03: Farrell membership + identity checked
against SEC EDGAR). Reads only public SEC files; no prices, so it is not a trial.

SEC asks automated clients to send a User-Agent with a contact. This script reads it from the environment variable
SEC_USER_AGENT (set it yourself, e.g. in your shell profile); it never stores the value in any file.

Steps for each (ticker, Wikipedia company name, months listed):
  1. candidates from https://www.sec.gov/Archives/edgar/cik-lookup-data.txt by normalised-name similarity
  2. for the top candidates, https://data.sec.gov/submissions/CIK##########.json: current and former names, and whether
     the entity filed a 10-K within ±2 years of the months the ticker was listed
  3. status: auto (one candidate with name score >= 0.90 and a 10-K in the window, runner-up < 0.80 or no 10-K),
     review (anything else with candidates), none (no candidate)
Output: data/source_checks/sec/name_cik_candidates.csv (gitignored). A person confirms the review rows; confirmed rows go
into scripts/h001_cik_review.csv (ticker, first_month, cik, evidence), which the membership build reads.
"""
from __future__ import annotations

import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pandas as pd

VAULT = Path(__file__).resolve().parents[1]
SEC = VAULT / "data" / "source_checks" / "sec"
LOOKUP_URL = "https://www.sec.gov/Archives/edgar/cik-lookup-data.txt"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik}.json"

ABBREV = {"BROS": "BROTHERS", "MTG": "MORTGAGE", "INTL": "INTERNATIONAL", "MGMT": "MANAGEMENT", "SVCS": "SERVICES",
          "SVC": "SERVICE", "CTRS": "CENTERS", "TECH": "TECHNOLOGY", "TECHS": "TECHNOLOGIES", "PHARM": "PHARMACEUTICAL",
          "PHARMS": "PHARMACEUTICALS", "NATL": "NATIONAL", "FINL": "FINANCIAL", "AMER": "AMERICA", "SYS": "SYSTEMS",
          "LABS": "LABORATORIES", "MFG": "MANUFACTURING", "ASSN": "ASSOCIATION", "FED": "FEDERAL", "INDS": "INDUSTRIES"}
DROP = {"INC", "INCORPORATED", "CORP", "CORPORATION", "CO", "COMPANY", "LTD", "LIMITED", "PLC", "THE", "NEW", "LLC",
        "LP", "NV", "SA", "AG", "HOLDING", "HOLDINGS", "CL", "CLASS", "A", "B", "DEL", "DE"}


def user_agent() -> str:
    ua = os.environ.get("SEC_USER_AGENT", "").strip()
    if not ua:
        raise SystemExit("ตั้งค่า SEC_USER_AGENT ก่อน (ชื่อโปรเจกต์ + อีเมลติดต่อ ตามที่ SEC กำหนด) เช่นใน ~/.zshrc")
    return ua


def get(url: str, tries: int = 5) -> bytes:
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": user_agent(), "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            time.sleep(0.15)  # SEC fair-access limit is 10 requests per second
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return b""
            if e.code not in (429, 500, 502, 503) or k == tries - 1:
                raise
            time.sleep(5 * 2 ** k)
    return b""


def norm(name: str) -> str:
    name = re.sub(r"/[A-Z]{2,3}/?", " ", name.upper())   # SEC state suffix like /DE/
    name = re.sub(r"\(.*?\)", " ", name.replace("&", " AND "))
    toks = [ABBREV.get(t, t) for t in re.findall(r"[A-Z0-9]+", name)]
    return " ".join(t for t in toks if t not in DROP)


def load_lookup() -> pd.DataFrame:
    path = SEC / "cik-lookup-data.txt"
    if not path.is_file():
        SEC.mkdir(parents=True, exist_ok=True)
        path.write_bytes(get(LOOKUP_URL))
    rows = []
    for line in path.read_text(encoding="latin-1").splitlines():
        m = re.match(r"^(.*):(\d{10}):\s*$", line)
        if m:
            rows.append((m.group(1), m.group(2)))
    df = pd.DataFrame(rows, columns=["name", "cik"])
    df["norm"] = df.name.map(norm)
    return df


def submissions(cik: str) -> dict:
    path = SEC / "submissions" / f"CIK{cik}.json"
    if not path.is_file():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(get(SUBMISSIONS_URL.format(cik=cik)) or b"{}")
    return json.loads(path.read_text() or "{}")


TENK = ("10-K", "10-K405", "10-KT")


def tenk_years(sub: dict) -> set[int]:
    """Years with a 10-K, from the "recent" block and every older page listed under filings.files (cached)."""
    blocks = [sub.get("filings", {}).get("recent", {})]
    for f in sub.get("filings", {}).get("files", []):
        path = SEC / "submissions" / f["name"]
        if not path.is_file():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(get(f"https://data.sec.gov/submissions/{f['name']}") or b"{}")
        blocks.append(json.loads(path.read_text() or "{}"))
    return {int(d[:4]) for b in blocks for f, d in zip(b.get("form", []), b.get("filingDate", [])) if f in TENK}


def propose(items: pd.DataFrame, top: int = 5) -> pd.DataFrame:
    """items: ticker, name, first_month, last_month."""
    lk = load_lookup()
    by_tok: dict[str, list[int]] = {}
    for i, n in enumerate(lk.norm):
        for t in set(n.split()):
            by_tok.setdefault(t, []).append(i)
    out = []
    for it in items.itertuples():
        q = norm(it.name)
        idx = set()
        for t in q.split():
            if len(by_tok.get(t, [])) < 20000:
                idx.update(by_tok.get(t, []))
        cands = []
        for i in idx:
            score = difflib.SequenceMatcher(None, q, lk.norm.iat[i]).ratio()
            if score >= 0.6:
                cands.append((score, lk.cik.iat[i], lk.name.iat[i]))
        best: dict[str, tuple] = {}
        for s, c, n in sorted(cands, reverse=True):
            best.setdefault(c, (s, c, n))
        ranked = sorted(best.values(), reverse=True)[:top]
        y0, y1 = int(it.first_month[:4]) - 2, int(it.last_month[:4]) + 2
        ev = []
        for s, c, n in ranked:
            sub = submissions(c)
            yrs = tenk_years(sub)
            ev.append({"cik": c, "sec_name": n, "score": round(s, 3), "current_name": sub.get("name", ""),
                       "former": "; ".join(f["name"] for f in sub.get("formerNames", [])[:4]),
                       "tenk_in_window": any(y0 <= y <= y1 for y in yrs),
                       "tickers_now": ",".join(sub.get("tickers", []))})
        # auto: exactly one candidate with name score >= 0.90 that filed a 10-K in the window
        status, chosen = "none", ""
        if ev:
            ok = [e for e in ev if e["tenk_in_window"] and e["score"] >= 0.90]
            if len(ok) == 1:
                status, chosen = "auto", ok[0]["cik"]
            else:
                status = "review"
        row = {"ticker": it.ticker, "wiki_name": it.name, "first_month": it.first_month, "last_month": it.last_month,
               "status": status, "cik": chosen}
        for j, e in enumerate(ev, 1):
            row.update({f"c{j}_{k}": v for k, v in e.items()})
        out.append(row)
    return pd.DataFrame(out)


def wiki_runs_without_cik() -> pd.DataFrame:
    """Runs of one ticker in consecutive month-end Wikipedia tables (cache from build_h001_membership.py) that never
    print a CIK. Returns ticker, name (latest in the run), first_month, last_month."""
    sys.path.insert(0, str(VAULT / "scripts"))
    import build_h001_membership as b
    pit, _ = b.farrell_pit(True)
    members = b.month_members(pit)
    wiki = {}
    for m in members:
        for r in b.wiki_revisions(m.end_time.normalize(), True):
            rows, _ = b.parse_table(b.wiki_content(r["revid"], True))
            if len(rows) >= b.MIN_ROWS:
                wiki[m] = {b.key(x["ticker"]): x for x in rows}
                break
    runs, open_ = [], {}
    for m in members:
        for k in list(open_):
            if k not in wiki[m]:
                runs.append(open_.pop(k))
        for k in wiki[m]:
            open_.setdefault(k, {"k": k, "ms": []})["ms"].append(m)
    runs += open_.values()
    out = []
    for r in runs:
        if any(wiki[m][r["k"]]["cik"] for m in r["ms"]):
            continue
        out.append({"ticker": wiki[r["ms"][-1]][r["k"]]["ticker"], "name": wiki[r["ms"][-1]][r["k"]]["name"],
                    "first_month": f"{r['ms'][0]:%Y-%m}", "last_month": f"{r['ms'][-1]:%Y-%m}"})
    return pd.DataFrame(out)


if __name__ == "__main__":
    items = wiki_runs_without_cik()
    print(f"Wikipedia ticker runs without a printed CIK: {len(items)} · distinct names {items.name.nunique()}")
    res = propose(items)
    path = SEC / "name_cik_candidates.csv"
    res.to_csv(path, index=False)
    print(f"status: {res.status.value_counts().to_dict()} · wrote {path.relative_to(VAULT)}")
    print("lookup file sha256:", __import__("hashlib").sha256((SEC / "cik-lookup-data.txt").read_bytes()).hexdigest()[:16])
