"""Deterministic lint for an LLM wiki vault.

The schema is data, not code: core/schema.yaml + packs/<pack>/schema.yaml + local/schema.yaml
(packs come from wiki.yaml). Rules that need code live in <layer>/lint_rules.py as
check(notes, vault, schema) -> (errors, warnings).

Errors (exit 1): bad YAML, missing frontmatter, wrong type for the folder, missing required field,
value outside an enum, nested object in frontmatter, broken wikilink, unknown project, OCR text without
ocr_by, pack rules.
Warnings (exit 0, or 1 with --strict): missing recommended field, orphan note, stale as_of.

Usage: python scripts/wiki_lint.py [--vault PATH] [--strict] [--quiet]
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wikilib import ROOT, ROOT_FILES, Note, empty, layers, load_schema, read_notes  # noqa: E402


def _plain(value) -> str:
    """'[[name]]' or 'name' -> 'name'."""
    return str(value).strip().removeprefix("[[").removesuffix("]]").split("|")[0].strip()


def _pack_rules(vault: Path, packs: list[str] | None):
    for name, path in layers(vault, packs):
        file = path / "lint_rules.py"
        if not file.is_file():
            continue
        spec = importlib.util.spec_from_file_location(f"lint_rules_{name.replace('-', '_')}", file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module.check


def lint_full(vault: Path, packs: list[str] | None = None, today: dt.date | None = None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    schema = load_schema(vault, packs)
    by_folder = {spec["folder"]: (name, spec) for name, spec in schema.items()}
    notes = read_notes(vault)
    stems = {n.stem for n in notes}
    today = today or dt.date.today()

    inbound: dict[str, int] = {}
    for note in notes:
        for target in note.links:
            # assets/ is local only (gitignored), so a missing image is not an error on a fresh clone
            if target.startswith("assets/"):
                continue
            stem = Path(target).stem
            if stem not in stems:
                errors.append(f"{note.rel}: wikilink เสีย [[{target}]]")
            elif note.rel not in ROOT_FILES and stem != note.stem:
                inbound[stem] = inbound.get(stem, 0) + 1

    typed: list[Note] = []
    for note in notes:
        if note.yaml_error:
            errors.append(f"{note.rel}: YAML ผิดรูปแบบ ({note.yaml_error})")
            continue
        if note.folder not in by_folder:
            continue
        kind, spec = by_folder[note.folder]
        meta = note.meta
        if meta is None:
            errors.append(f"{note.rel}: ไม่มี frontmatter")
            continue
        if meta.get("type") != kind:
            errors.append(f"{note.rel}: type ควรเป็น '{kind}' แต่เป็น '{meta.get('type')}'")
            continue
        typed.append(note)

        for key in spec["required"]:
            if key not in meta:
                errors.append(f"{note.rel}: ขาด field '{key}'")
        for key, value in meta.items():
            if isinstance(value, dict):
                errors.append(f"{note.rel}: field '{key}' ซ้อน object ไม่ได้ (ต้อง flat)")
            allowed = spec["enums"].get(key)
            if allowed is not None and (value or "") not in allowed:
                errors.append(f"{note.rel}: {key}='{value}' ไม่อยู่ใน {sorted(map(str, allowed))}")

        if str(meta.get("text_origin") or "").startswith("ocr") and empty(meta.get("ocr_by")):
            errors.append(f"{note.rel}: text_origin '{meta['text_origin']}' ต้องมี 'ocr_by' (engine หรือโมเดลที่ใช้ OCR)")

        project = meta.get("project")
        if not empty(project) and "project" in schema:
            for name in project if isinstance(project, list) else [project]:
                if not (vault / schema["project"]["folder"] / f"{_plain(name)}.md").is_file():
                    errors.append(f"{note.rel}: project '{_plain(name)}' ไม่มีหน้าใน {schema['project']['folder']}/")

        for key in spec["recommended"]:
            if empty(meta.get(key)):
                warnings.append(f"{note.rel}: ควรมี '{key}'")
        if not spec["orphan_ok"] and not inbound.get(note.stem):
            warnings.append(f"{note.rel}: ไม่มีโน้ตอื่นลิงก์มาหา (orphan)")
        limit, as_of = spec["stale_after_days"], meta.get("as_of")
        if limit and isinstance(as_of, dt.date) and (today - as_of).days > limit:
            warnings.append(f"{note.rel}: as_of {as_of} เก่ากว่า {limit} วัน ควรตรวจว่ายังจริงอยู่ไหม")

    for check in _pack_rules(vault, packs):
        more_errors, more_warnings = check(typed, vault, schema)
        errors += more_errors
        warnings += more_warnings
    return errors, warnings


def lint(vault: Path, packs: list[str] | None = None) -> list[str]:
    """Errors only (what the hooks block on)."""
    return lint_full(vault, packs)[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", type=Path, default=ROOT)
    parser.add_argument("--strict", action="store_true", help="นับ warning เป็น error")
    parser.add_argument("--quiet", action="store_true", help="ไม่พิมพ์ warning")
    args = parser.parse_args()
    # Windows consoles default to cp1252/cp874, which cannot print Thai messages.
    sys.stdout.reconfigure(encoding="utf-8")

    errors, warnings = lint_full(args.vault)
    for err in errors:
        print(f"ERROR  {err}")
    if not args.quiet:
        for warn in warnings:
            print(f"WARN   {warn}")
    failed = bool(errors) or (args.strict and bool(warnings))
    print(f"\n{'FAIL' if failed else 'PASS'}: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
