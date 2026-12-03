"""Evaluate the pre-registered kill criteria of H-001 from experiment notes (Holm–Bonferroni for criterion 2).

Reads `experiments/E-*.md` written by `scripts/test_h001_hedge_ratio.py` and prints, for each candidate variant, whether
it passes each criterion. It only reads notes and never writes, so it is not a trial. The decision (status, verdict)
stays with `/log-experiment` after the Reviewer has passed every experiment used.

Kill criteria (H-001 Pre-registration, frontmatter `kill_criteria`), on `out_of_sample`:
  reject H-001 if BOTH candidates (`static_ret_ols`, `rolling_ret_ols_60d`) fail at least one of
    1. net_sharpe(candidate) > net_sharpe(ew_1to1)
    2. Holm–Bonferroni adjusted one-sided p-value (m = 2 comparisons) < 0.05 for BOTH tests
       (HAC delta method `p_hac_vs_ew` and circular block bootstrap `p_boot_vs_ew`); Holm is applied separately per test
    3. net_sharpe(candidate) > 0
  H-001 survives when at least one candidate passes all three.

Inputs come from frontmatter fields `variant`, `sample`, `reviewer_verdict`, `known_biases`, `code_ref` and the
unrounded `sharpe_exact`, `p_hac_vs_ew_exact`, `p_boot_vs_ew_exact`, `diff_sharpe_vs_ew_exact` (added by H-001 deviation
D-2). A note without `*_exact` falls back to the rounded fields (p 4 decimals, Sharpe 3); the script then marks a
criterion BOUNDARY when rounding alone could flip it, and such a case must be resolved before deciding.

Usage:
  uv run python scripts/h001_kill_criteria.py                       # out_of_sample (the decision sample)
  uv run python scripts/h001_kill_criteria.py --sample in_sample    # preview only, never a decision
  uv run python scripts/h001_kill_criteria.py --use E-004 --use E-005 --use E-006   # pick runs when a variant has several
  uv run python scripts/h001_kill_criteria.py --self-test
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import yaml

VAULT = Path(__file__).resolve().parents[1]
HYPOTHESIS = "H-001"
BASELINE = "ew_1to1"
CANDIDATES = ("static_ret_ols", "rolling_ret_ols_60d")
ALPHA = 0.05
P_TESTS = (("p_hac_vs_ew", "HAC delta"), ("p_boot_vs_ew", "block bootstrap"))
P_ROUND = 0.5e-4   # half a unit of the 4th decimal (test script rounds p-values to 4 dp)
SR_ROUND = 0.5e-3  # half a unit of the 3rd decimal (Sharpe rounded to 3 dp)


def holm(pvals: dict[str, float]) -> dict[str, float]:
    """Holm step-down adjusted p-values: adj_(i) = max_{j<=i} min(1, (m-j+1) * p_(j))."""
    order = sorted(pvals, key=lambda k: (pvals[k], k))
    m, running, out = len(order), 0.0, {}
    for j, k in enumerate(order):
        running = max(running, min(1.0, (m - j) * pvals[k]))
        out[k] = running
    return out


def read_meta(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    if not text.startswith("---") or end == -1:
        return {}
    return yaml.safe_load(text[3:end]) or {}


def value(meta: dict, field: str) -> tuple[float, bool]:
    """(value, exact): prefer the unrounded `<field>_exact`, fall back to the rounded field."""
    if meta.get(f"{field}_exact") not in (None, ""):
        return float(meta[f"{field}_exact"]), True
    return float(meta[field]), False


def has_run(meta: dict) -> bool:  # same rule as test_h001_hedge_ratio.py
    return bool(meta.get("run_at")) or any(meta.get(k) not in (None, "") for k in ("sharpe", "ann_return", "t_stat", "max_dd"))


def collect(vault: Path, sample: str, use: list[str]) -> tuple[dict[str, tuple[str, dict]], list[str]]:
    errors, by_variant = [], {}
    for path in sorted((vault / "experiments").glob("E-*.md")):
        meta = read_meta(path)
        if f"[[{HYPOTHESIS}]]" not in str(meta.get("hypothesis", "")) or meta.get("sample") != sample or not has_run(meta):
            continue
        if use and path.stem not in use:
            continue
        by_variant.setdefault(meta.get("variant"), []).append((path.stem, meta))
    chosen = {}
    for v in (BASELINE, *CANDIDATES):
        runs = by_variant.get(v, [])
        if not runs:
            errors.append(f"ไม่มี experiment ของ `{v}` ({sample}) ใน experiments/")
        elif len(runs) > 1:
            errors.append(f"`{v}` ({sample}) มีหลาย experiment: {[s for s, _ in runs]} · เลือกด้วย --use (ทุกครั้งที่รันนับเป็น trial)")
        else:
            chosen[v] = runs[0]
    return chosen, errors


def evaluate(chosen: dict[str, tuple[str, dict]], sample: str) -> int:
    warnings: list[str] = []
    base_id, base = chosen[BASELINE]
    for v, (eid, m) in chosen.items():
        if m.get("reviewer_verdict") != "pass":
            warnings.append(f"{eid} (`{v}`) reviewer_verdict = {m.get('reviewer_verdict')!r} ยังใช้ตัดสินไม่ได้")
        if "oos-before-review" in (m.get("known_biases") or []):
            warnings.append(f"{eid} (`{v}`) รัน out_of_sample ก่อน in_sample ผ่าน Reviewer (oos-before-review)")
    refs = {m.get("code_ref") for _, m in chosen.values()}
    if len(refs) > 1:
        warnings.append(f"code_ref ไม่ตรงกันระหว่าง experiment: {sorted(map(str, refs))}")

    print(f"== {HYPOTHESIS} kill criteria · sample = {sample} · alpha = {ALPHA} · Holm m = {len(CANDIDATES)}")
    sr_b, sr_b_exact = value(base, "sharpe")
    print(f"  baseline `{BASELINE}`: {base_id} · net sharpe {sr_b:.6g}")
    adjusted, p_exact = {}, {}
    for field, label in P_TESTS:
        got = {v: value(chosen[v][1], field) for v in CANDIDATES}
        raw = {v: got[v][0] for v in CANDIDATES}
        p_exact[field] = all(e for _, e in got.values())
        adjusted[field] = holm(raw)
        print(f"  {label} ({field}{'_exact' if p_exact[field] else ' ปัด 4 ตำแหน่ง'}): " + " · ".join(
            f"{v} raw {raw[v]:.6g} → Holm {adjusted[field][v]:.6g}" for v in CANDIDATES))

    survivors = []
    for v in CANDIDATES:
        eid, m = chosen[v]
        sr, sr_exact = value(m, "sharpe")
        c1 = sr > sr_b
        c1_edge = not (sr_exact and sr_b_exact) and abs(sr - sr_b) <= 2 * SR_ROUND
        diff = m.get("diff_sharpe_vs_ew_exact", m.get("diff_sharpe_vs_ew"))
        if diff not in (None, "") and (float(diff) > 0) != c1 and not c1_edge:
            warnings.append(f"{eid}: ทิศของ diff_sharpe_vs_ew ({diff}) ไม่ตรงกับการเทียบ sharpe ของสองไฟล์ ตรวจว่าใช้ข้อมูลชุดเดียวกัน")
        c2_parts, c2_edge = [], False
        for field, label in P_TESTS:
            a = adjusted[field][v]
            c2_parts.append(a < ALPHA)
            # Holm multiplies by at most m, so rounding error in the adjusted value is at most m * P_ROUND
            c2_edge |= not p_exact[field] and abs(a - ALPHA) <= len(CANDIDATES) * P_ROUND
        c2 = all(c2_parts)
        c3 = sr > 0
        c3_edge = not sr_exact and abs(sr) <= SR_ROUND
        passed = c1 and c2 and c3
        tag = lambda ok, edge: ("PASS" if ok else "FAIL") + (" (BOUNDARY)" if edge else "")
        if not (sr_exact and sr_b_exact and all(p_exact.values())):
            warnings.append(f"{eid} (`{v}`) หรือ baseline ไม่มีฟิลด์ *_exact ใช้ค่าที่ปัดแทน (experiment ก่อน D-2)")
        print(f"  `{v}` ({eid}): net sharpe {sr:.6g}")
        print(f"    1. net_sharpe > ew_1to1 ({sr:.6g} vs {sr_b:.6g}): {tag(c1, c1_edge)}")
        print(f"    2. Holm p < {ALPHA} ทั้งสองวิธี "
              f"(HAC {adjusted['p_hac_vs_ew'][v]:.6g}, boot {adjusted['p_boot_vs_ew'][v]:.6g}): {tag(c2, c2_edge)}")
        print(f"    3. net_sharpe > 0: {tag(c3, c3_edge)}")
        if c1_edge or c2_edge or c3_edge:
            warnings.append(f"{eid} (`{v}`): มีเกณฑ์ที่ค่าอยู่ในระยะปัดเศษ ต้องหาค่าที่ไม่ปัดก่อนตัดสิน")
        if passed:
            survivors.append(v)

    if survivors:
        print(f"  RESULT: ไม่เข้าเงื่อนไข reject (ตัวแทนที่ผ่านครบ 3 ข้อ: {', '.join(survivors)})")
    else:
        print("  RESULT: เข้าเงื่อนไข reject (ทั้งสองตัวแทนไม่ผ่านอย่างน้อยหนึ่งข้อ)")
    if sample != "out_of_sample":
        warnings.append("sample นี้ไม่ใช่ out_of_sample ผลนี้เป็นการดูล่วงหน้าเท่านั้น kill criteria ใช้ตัดสินบน out_of_sample")
    for w in warnings:
        print(f"  WARN: {w}")
    return 0


# ---------------------------------------------------------------- self-test
def _note(eid, variant, sample, sharpe, p_hac, p_boot, diff, verdict="pass", exact=None):
    fm = dict(type="experiment", id=eid, hypothesis=f"[[{HYPOTHESIS}]]", trial_no=1, code_ref="abc123", variant=variant,
              sample=sample, sharpe=round(sharpe, 3), diff_sharpe_vs_ew=round(diff, 3), p_hac_vs_ew=round(p_hac, 4),
              p_boot_vs_ew=round(p_boot, 4), known_biases=["broker-delisted-coverage-unverified"],
              reviewer_verdict=verdict, run_at="2026-12-03T00:00:00Z")
    if exact:  # like test_h001_hedge_ratio.py after D-2
        fm.update(sharpe_exact=sharpe, diff_sharpe_vs_ew_exact=diff, p_hac_vs_ew_exact=p_hac, p_boot_vs_ew_exact=p_boot)
    return "---\n" + yaml.safe_dump(fm, sort_keys=False) + "---\n\n# " + eid + "\n"


def self_test() -> int:
    fails = []
    # Holm with known values: p = (0.01, 0.04) → (0.02, 0.04); p = (0.03, 0.02) → (0.04, 0.04)
    if holm({"a": 0.01, "b": 0.04}) != {"a": 0.02, "b": 0.04}:
        fails.append("holm 1")
    h = holm({"a": 0.03, "b": 0.02})
    if abs(h["a"] - 0.04) > 1e-12 or abs(h["b"] - 0.04) > 1e-12:
        fails.append(f"holm 2 {h}")
    if holm({"a": 0.6, "b": 0.7}) != {"a": 1.0, "b": 1.0}:
        fails.append("holm cap at 1")

    import contextlib
    import io

    def run(notes):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "experiments").mkdir()
            for eid, text in notes.items():
                (Path(d) / "experiments" / f"{eid}.md").write_text(text, encoding="utf-8")
            chosen, errors = collect(Path(d), "out_of_sample", [])
            if errors:
                return "ERR " + "; ".join(errors)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                evaluate(chosen, "out_of_sample")
            return buf.getvalue()

    o = "out_of_sample"
    # static passes everything: raw p 0.01 → Holm 0.02 (<0.05) in both tests
    out = run({"E-1": _note("E-1", BASELINE, o, 0.30, 0.5, 0.5, 0.0),
               "E-2": _note("E-2", "static_ret_ols", o, 0.60, 0.01, 0.012, 0.30),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, 0.20, 0.40, 0.45, -0.10)})
    if "ไม่เข้าเงื่อนไข reject" not in out or "static_ret_ols" not in out.split("RESULT")[1]:
        fails.append("survive case\n" + out)
    # raw p 0.03 would pass alone but Holm (0.03 * 2 = 0.06) fails → reject
    out = run({"E-1": _note("E-1", BASELINE, o, 0.30, 0.5, 0.5, 0.0),
               "E-2": _note("E-2", "static_ret_ols", o, 0.60, 0.03, 0.02, 0.30),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, 0.50, 0.30, 0.20, 0.20)})
    if "เข้าเงื่อนไข reject (ทั้งสอง" not in out:
        fails.append("holm-reject case\n" + out)
    # criterion 3: beats baseline with tiny p but net sharpe negative → fails
    out = run({"E-1": _note("E-1", BASELINE, o, -0.50, 0.5, 0.5, 0.0),
               "E-2": _note("E-2", "static_ret_ols", o, -0.10, 0.001, 0.001, 0.40),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, -0.20, 0.002, 0.002, 0.30)})
    if "เข้าเงื่อนไข reject (ทั้งสอง" not in out:
        fails.append("negative-sharpe case\n" + out)
    # boundary: Holm-adjusted p exactly at the rounding edge → BOUNDARY warning; pending verdict → warning
    out = run({"E-1": _note("E-1", BASELINE, o, 0.30, 0.5, 0.5, 0.0, "pending"),
               "E-2": _note("E-2", "static_ret_ols", o, 0.60, 0.025, 0.01, 0.30),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, 0.20, 0.40, 0.45, -0.10)})
    if "BOUNDARY" not in out or "pending" not in out:
        fails.append("boundary/pending case\n" + out)
    # duplicate runs of one variant → refuse
    out = run({"E-1": _note("E-1", BASELINE, o, 0.30, 0.5, 0.5, 0.0),
               "E-2": _note("E-2", "static_ret_ols", o, 0.60, 0.01, 0.01, 0.30),
               "E-4": _note("E-4", "static_ret_ols", o, 0.70, 0.01, 0.01, 0.40),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, 0.20, 0.40, 0.45, -0.10)})
    if not out.startswith("ERR") or "--use" not in out:
        fails.append("duplicate case\n" + out)
    # exact fields decide a case that rounding hides: raw p 0.024996 rounds to 0.0250 (Holm 0.05 → FAIL),
    # but the exact Holm value 0.049992 < 0.05 → PASS, with no BOUNDARY flag
    out = run({"E-1": _note("E-1", BASELINE, o, 0.30, 0.5, 0.5, 0.0, exact=True),
               "E-2": _note("E-2", "static_ret_ols", o, 0.60, 0.024996, 0.01, 0.30, exact=True),
               "E-3": _note("E-3", "rolling_ret_ols_60d", o, 0.20, 0.40, 0.45, -0.10, exact=True)})
    if "ไม่เข้าเงื่อนไข reject" not in out or "BOUNDARY" in out or "ไม่มีฟิลด์ *_exact" in out:
        fails.append("exact case\n" + out)

    if fails:
        print("FAIL:\n" + "\n".join(fails))
        return 1
    print("PASS: H-001 kill-criteria self-test (Holm values, survive, Holm-reject, negative Sharpe, boundary, duplicates, exact fields)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sample", choices=["out_of_sample", "in_sample"], default="out_of_sample")
    ap.add_argument("--use", action="append", default=[], help="experiment id to use (repeat); needed when a variant has several runs")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    chosen, errors = collect(VAULT, args.sample, args.use)
    if errors:
        for e in errors:
            print(f"REFUSED  {e}")
        return 2
    return evaluate(chosen, args.sample)


if __name__ == "__main__":
    sys.exit(main())
