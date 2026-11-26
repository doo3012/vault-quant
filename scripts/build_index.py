"""Generate index.md: one line per note, grouped by type, from frontmatter only.

index.md is the map an agent reads first. It is generated (never hand-edited) so it cannot drift
from the notes and never becomes a merge-conflict hot spot. The line text is the note's `summary`
field, falling back to `title` / `name` / the first heading.

Usage: python scripts/build_index.py [--vault PATH] [--check]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wikilib import ROOT, empty, load_config, load_schema, read_notes  # noqa: E402

HEADER = ("# Index\n\n"
          "<!-- สร้างด้วย scripts/build_index.py จาก frontmatter ของทุกโน้ต ห้ามแก้ไฟล์นี้ตรงๆ "
          "ถ้าบรรทัดไหนไม่ชัด ให้แก้ field `summary` ของโน้ตนั้นแล้วรันสคริปต์ใหม่ -->\n\n")
EXTRA = ("status", "project", "doc_type", "period", "reviewer_verdict")   # shown after the summary when set


def _one_line(value) -> str:
    return re.sub(r"\s+", " ", str(value)).strip()


def render(vault: Path, packs: list[str] | None = None) -> str:
    schema = load_schema(vault, packs)
    by_folder = {spec["folder"]: name for name, spec in schema.items()}
    groups: dict[str, list[str]] = {name: [] for name in schema}
    for note in read_notes(vault):
        kind = by_folder.get(note.folder)
        if kind is None or not note.meta:
            continue
        meta = note.meta
        heading = re.search(r"^#\s+(.+)$", note.body, re.M)
        text = next((meta[k] for k in ("summary", "title", "name") if not empty(meta.get(k))),
                    heading.group(1) if heading else "")
        extra = " · ".join(f"{k}: {_one_line(meta[k])}" for k in EXTRA if not empty(meta.get(k)))
        line = f"- [[{note.stem}]]"
        if text:
            line += f" — {_one_line(text)}"
        if extra:
            line += f" ({extra})"
        groups[kind].append(line)

    name = load_config(vault).get("name") or vault.name
    out = [HEADER + f"vault: **{name}** · {sum(map(len, groups.values()))} โน้ต\n"]
    for kind, lines in groups.items():
        if lines:
            out.append(f"\n## {schema[kind]['folder']} ({len(lines)})\n\n" + "\n".join(sorted(lines)) + "\n")
    return "".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="ไม่เขียนไฟล์ แค่ตรวจว่า index.md ตรงกับโน้ต")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    want = render(args.vault)
    path = args.vault / "index.md"
    current = path.read_text(encoding="utf-8") if path.is_file() else None
    if current == want:
        print("index.md OK")
        return 0
    if args.check:
        print("index.md OUT OF DATE  รัน python scripts/build_index.py")
        return 1
    path.write_text(want, encoding="utf-8", newline="\n")
    print("WROTE  index.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
