"""Tests for the base tooling: schema layers, lint, index and skill sync. Run: python -m pytest scripts packs"""
from __future__ import annotations

import datetime as dt
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index  # noqa: E402
import sync_skills  # noqa: E402
import wiki_lint  # noqa: E402
from wikilib import ROOT, available_packs, load_schema  # noqa: E402

SOURCE = """---
type: source
id: {stem}
title: "t"
doc_type: {doc_type}
published: 2026-01-01
url: "https://example.com"
status: ingested
summary: "s"
{extra}---
ดู [[c1]]
"""
CONCEPT = "---\ntype: concept\ntitle: c\nsummary: s\n---\nหลักฐาน [[s1]]\n"


def write(vault: Path, rel: str, text: str) -> None:
    path = vault / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def vault_with(tmp_path: Path, doc_type: str = "article", extra: str = "") -> Path:
    write(tmp_path, "sources/s1.md", SOURCE.format(stem="s1", doc_type=doc_type, extra=extra))
    write(tmp_path, "concepts/c1.md", CONCEPT)
    return tmp_path


def test_schema_layers_merge():
    core = load_schema(ROOT, packs=[])
    assert {"source", "concept", "article", "project"} <= set(core)
    assert "10-K" not in core["source"]["enums"]["doc_type"]
    quant = load_schema(ROOT, packs=["papers", "quant"])
    assert "10-K" in quant["source"]["enums"]["doc_type"] and "article" in quant["source"]["enums"]["doc_type"]
    assert {"paper", "company", "hypothesis", "experiment", "factor"} <= set(quant)
    assert {"eval", "decision"} <= set(load_schema(ROOT, packs=["ai-engineering"]))


def test_every_pack_loads():
    for pack in available_packs():
        load_schema(ROOT, packs=[pack])
        sync_skills.expected(ROOT, packs=[pack])


def test_clean_vault_passes(tmp_path):
    assert wiki_lint.lint_full(vault_with(tmp_path), packs=[]) == ([], [])


def test_errors(tmp_path):
    vault = vault_with(tmp_path, doc_type="10-K", extra="project: nope\nnested: {a: 1}\n")
    write(vault, "concepts/c2.md", "---\ntype: source\ntitle: x\n---\n[[missing]]\n")
    write(vault, "articles/a1.md", "no frontmatter\n")
    write(vault, "projects/p1.md", "---\ntype: project\ntitle: p\nstatus: active\nsummary: s\n---\n")
    errors, _ = wiki_lint.lint_full(vault, packs=[])
    text = "\n".join(errors)
    for expected in ("doc_type='10-K' ไม่อยู่ใน", "project 'nope' ไม่มีหน้า", "field 'nested' ซ้อน object",
                     "type ควรเป็น 'concept'", "wikilink เสีย [[missing]]", "articles/a1.md: ไม่มี frontmatter"):
        assert expected in text, expected


def test_project_field_accepts_existing_project(tmp_path):
    vault = vault_with(tmp_path, extra='project: "[[p1]]"\n')
    write(vault, "projects/p1.md", "---\ntype: project\ntitle: p\nstatus: active\nsummary: s\n---\n")
    assert wiki_lint.lint_full(vault, packs=[])[0] == []


def test_ocr_text_needs_ocr_by(tmp_path):
    vault = vault_with(tmp_path, extra="text_origin: ocr-llm\n")
    assert any("ต้องมี 'ocr_by'" in e for e in wiki_lint.lint_full(vault, packs=[])[0])
    vault = vault_with(tmp_path, extra='text_origin: ocr-llm\nocr_by: "some-model"\n')
    assert wiki_lint.lint_full(vault, packs=[])[0] == []
    vault = vault_with(tmp_path, extra="text_origin: guessed\n")
    assert any("text_origin='guessed'" in e for e in wiki_lint.lint_full(vault, packs=[])[0])


def test_warnings_orphan_summary_stale(tmp_path):
    write(tmp_path, "concepts/lonely.md", "---\ntype: concept\ntitle: c\n---\n")
    write(tmp_path, "companies/ABC.md",
          "---\ntype: company\nticker: ABC\nname: A\nexchange: SET\nsummary: s\nas_of: 2025-01-01\n---\n")
    errors, warnings = wiki_lint.lint_full(tmp_path, packs=["quant"], today=dt.date(2026, 1, 1))
    text = "\n".join(warnings)
    assert errors == []
    assert "concepts/lonely.md: ควรมี 'summary'" in text
    assert "concepts/lonely.md: ไม่มีโน้ตอื่นลิงก์มาหา" in text
    assert "companies/ABC.md: as_of 2025-01-01 เก่ากว่า 200 วัน" in text
    assert "companies/ABC.md: ไม่มีโน้ตอื่นลิงก์มาหา" not in text      # orphan_ok


def test_index_and_log_links_do_not_count_as_inbound(tmp_path):
    write(tmp_path, "concepts/lonely.md", "---\ntype: concept\ntitle: c\nsummary: s\n---\n")
    write(tmp_path, "index.md", "- [[lonely]]\n- [[deleted-note]]\n")      # stale index: generated, never linted
    write(tmp_path, "log.md", "- 2026-01-01 · ingest · [[lonely]]\n")
    errors, warnings = wiki_lint.lint_full(tmp_path, packs=[])
    assert errors == [] and any("orphan" in w for w in warnings)


def test_quant_rules(tmp_path):
    vault = vault_with(tmp_path, doc_type="10-K")
    write(vault, "hypotheses/H-001.md",
          "---\ntype: hypothesis\nid: H-001\nstatus: testing\nsource_papers: []\nsignal: x\nuniverse: u\n"
          "in_sample: a\nout_of_sample: b\nexpected_sign: positive\nkill_criteria: k\ntest_script: scripts/none.py\n---\n")
    for name in ("E-001", "E-002"):
        write(vault, f"experiments/{name}.md",
              f"---\ntype: experiment\nid: {name}\nhypothesis: \"[[H-001]]\"\ntrial_no: 1\ncode_ref: c\ncosts_bps: 30\n"
              "sample: in_sample\nknown_biases: []\nreviewer_verdict: pass\n---\n")
    text = "\n".join(wiki_lint.lint_full(vault, packs=["quant"])[0])
    for expected in ("doc_type '10-K' ต้องมี 'company'", "test_script 'scripts/none.py' ไม่มีไฟล์อยู่จริง",
                     "verdict 'pass' แต่ยังไม่มี metric 'sharpe'", "trial_no 1 ซ้ำกับ experiments/E-001.md"):
        assert expected in text, expected


def test_examples_follow_the_schema(tmp_path):
    """The format examples that skills point to must themselves pass the lint."""
    shutil.copytree(ROOT / "core" / "examples", tmp_path, dirs_exist_ok=True)
    (tmp_path / "README.md").unlink()
    (tmp_path / "papers").mkdir()
    shutil.copy(ROOT / "packs" / "papers" / "examples" / "example-author-2020.md", tmp_path / "papers")
    errors, warnings = wiki_lint.lint_full(tmp_path, packs=["papers"])
    assert errors == []
    assert [w for w in warnings if "papers/" not in w] == []     # the paper example stands alone (orphan only)


def test_index_is_deterministic_and_uses_summary(tmp_path):
    vault = vault_with(tmp_path)
    first = build_index.render(vault, packs=[])
    assert first == build_index.render(vault, packs=[])
    assert "- [[s1]] — s (status: ingested · doc_type: article)" in first
    assert "## sources (1)" in first and "## concepts (1)" in first


def test_sync_outputs_and_local_override(tmp_path):
    want = sync_skills.expected(tmp_path, packs=["papers", "quant"])
    names = {p.relative_to(tmp_path).as_posix() for p in want}
    for expected in (".claude/skills/ingest/SKILL.md", ".claude/skills/ingest-paper/SKILL.md",
                     ".claude/skills/log-experiment/SKILL.md", ".claude/agents/reviewer.md",
                     ".agents/skills/reviewer/SKILL.md", "AGENTS.packs.md"):
        assert expected in names, expected
    reviewer = want[tmp_path / ".agents" / "skills" / "reviewer" / "SKILL.md"]
    assert "\ntools:" not in reviewer and sync_skills.MARKER in reviewer
    assert "$ARGUMENTS" not in want[tmp_path / ".agents" / "skills" / "ingest" / "SKILL.md"]
    assert "Pack: quant" in want[tmp_path / "AGENTS.packs.md"]

    write(tmp_path, "local/skills/ingest/SKILL.md", "---\nname: ingest\ndescription: mine\n---\nLOCAL\n")
    write(tmp_path, "local/AGENTS.md", "กติกาของ vault นี้")
    want = sync_skills.expected(tmp_path, packs=[])
    assert "LOCAL" in want[tmp_path / ".claude" / "skills" / "ingest" / "SKILL.md"]
    assert "กติกาของ vault นี้" in want[tmp_path / "AGENTS.packs.md"]


def test_generated_skills_in_repo_are_current():
    want = sync_skills.expected(ROOT)
    stale = [p for p, text in want.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    assert stale == [], "รัน python scripts/sync_skills.py"
