from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trial_count  # noqa: E402


def write(vault: Path, rel: str, text: str) -> None:
    path = vault / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_counts_across_projects(tmp_path):
    write(tmp_path, "hypotheses/H-001.md", "---\nid: H-001\nproject: statistical-arbitrage\n---\n")
    write(tmp_path, "hypotheses/H-002.md", "---\nid: H-002\nproject: \"[[orderflow-scalping]]\"\n---\n")
    write(tmp_path, "hypotheses/H-003.md", "---\nid: H-003\n---\n")
    for i, hyp in enumerate(["H-001", "H-001", "H-002", "H-003", "H-003", "H-003"], 1):
        write(tmp_path, f"experiments/E-{i:03}.md", f"---\nid: E-{i:03}\nhypothesis: \"[[{hyp}]]\"\n---\n")
    result = trial_count.count(tmp_path)
    assert result["total"] == 6
    assert result["per_hypothesis"] == {"H-001": 2, "H-002": 1, "H-003": 3}
    assert result["per_project"] == {"statistical-arbitrage": 2, "orderflow-scalping": 1, "(ไม่ระบุ project)": 3}


def test_empty_vault(tmp_path):
    assert trial_count.count(tmp_path) == {"total": 0, "per_project": {}, "per_hypothesis": {}}
