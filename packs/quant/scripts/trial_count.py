"""Count backtest trials across the whole vault, per project and per hypothesis.

Why: the best of N noise-only trials looks better as N grows, so a t-stat has to be judged against
every trial that was run, not only the trials of its own hypothesis or project. Read-only.

Usage: python packs/quant/scripts/trial_count.py [--vault PATH] [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

VAULT = Path(__file__).resolve().parents[3]
WIKILINK = re.compile(r"\[\[([^\]|#]+)")


def _meta(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    if not text.startswith("---") or end == -1:
        return {}
    try:
        meta = yaml.safe_load(text[3:end]) or {}
    except yaml.YAMLError:
        return {}
    return meta if isinstance(meta, dict) else {}


def _name(value) -> str:
    found = WIKILINK.findall(str(value or ""))
    return (found[0] if found else str(value or "")).strip()


def count(vault: Path) -> dict:
    project_of = {}
    for path in sorted((vault / "hypotheses").glob("*.md")):
        meta = _meta(path)
        project_of[path.stem] = _name(meta.get("project")) or "(ไม่ระบุ project)"
        if meta.get("id"):
            project_of[str(meta["id"])] = project_of[path.stem]

    per_hypothesis: dict[str, int] = {}
    for path in sorted((vault / "experiments").glob("*.md")):
        hyp = _name(_meta(path).get("hypothesis")) or "(ไม่ระบุ hypothesis)"
        per_hypothesis[hyp] = per_hypothesis.get(hyp, 0) + 1

    per_project: dict[str, int] = {}
    for hyp, n in per_hypothesis.items():
        project = project_of.get(hyp, "(ไม่ระบุ project)")
        per_project[project] = per_project.get(project, 0) + n
    return {"total": sum(per_hypothesis.values()), "per_project": per_project, "per_hypothesis": per_hypothesis}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", type=Path, default=VAULT)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    result = count(args.vault)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    print(f"trial ทั้ง vault: {result['total']}")
    for title, key in (("ต่อ project", "per_project"), ("ต่อ hypothesis", "per_hypothesis")):
        print(f"\n{title}")
        for name, n in sorted(result[key].items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"  {n:>4}  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
