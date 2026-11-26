"""Lint rules of the quant pack that a schema cannot express.

- company documents (56-1, 10-K, 10-Q, MD&A, shareholder letter) must name the company and period
- a hypothesis past `idea` must be fully pre-registered, with a test_script that exists
- a rejected hypothesis needs rejected_reason (the graveyard is a status, not a deletion)
- an experiment with a verdict needs its metrics; trial_no is unique per hypothesis
- (warning) a concept id in atoms/_concepts.json has no page in concepts/
"""
from __future__ import annotations

import json
import re
from pathlib import Path

WIKILINK = re.compile(r"\[\[([^\]|#]+)")
COMPANY_DOCS = {"56-1", "10-K", "10-Q", "MD&A", "shareholder-letter"}
# Fields that must be filled once a hypothesis leaves the "idea" stage.
PREREG = ["signal", "universe", "in_sample", "out_of_sample", "expected_sign", "kill_criteria", "test_script"]
METRICS = ["sharpe", "ann_return", "t_stat", "max_dd"]


def _empty(value) -> bool:
    return value is None or value == "" or value == []


def check(notes, vault: Path, schema: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    trials: dict[tuple[str, int], str] = {}

    for note in notes:
        meta, rel, kind = note.meta, note.rel, note.meta.get("type")

        if kind == "source" and meta.get("doc_type") in COMPANY_DOCS:
            for key in ("company", "period"):
                if _empty(meta.get(key)):
                    errors.append(f"{rel}: doc_type '{meta.get('doc_type')}' ต้องมี '{key}'")

        if kind == "hypothesis":
            status = meta.get("status")
            if status != "idea":
                for key in PREREG:
                    if _empty(meta.get(key)):
                        errors.append(f"{rel}: status '{status}' ต้อง pre-register '{key}' ก่อน")
                script = meta.get("test_script")
                if not _empty(script) and not (vault / str(script)).is_file():
                    errors.append(f"{rel}: test_script '{script}' ไม่มีไฟล์อยู่จริง")
            if status == "rejected" and _empty(meta.get("rejected_reason")):
                errors.append(f"{rel}: ส่งเข้า graveyard ต้องมี rejected_reason")

        if kind == "experiment":
            verdict = meta.get("reviewer_verdict")
            if verdict in {"pass", "fail"}:
                for key in METRICS:
                    if _empty(meta.get(key)):
                        errors.append(f"{rel}: verdict '{verdict}' แต่ยังไม่มี metric '{key}'")
            hyp = WIKILINK.findall(str(meta.get("hypothesis", "")))
            trial = meta.get("trial_no")
            if hyp and isinstance(trial, int):
                key = (hyp[0], trial)
                if key in trials:
                    errors.append(f"{rel}: trial_no {trial} ซ้ำกับ {trials[key]}")
                trials[key] = rel

    registry = vault / "atoms" / "_concepts.json"
    if registry.is_file():
        try:
            ids = json.loads(registry.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            errors.append("atoms/_concepts.json: JSON ผิดรูปแบบ")
            ids = {}
        for cid in ids:
            if not (vault / "concepts" / f"{cid}.md").is_file():
                warnings.append(f"atoms/_concepts.json: concept '{cid}' ยังไม่มีหน้า concepts/{cid}.md")
    return errors, warnings
