"""Claude Code PostToolUse hook: after a Markdown note in the vault is written, rebuild index.md and run wiki_lint.

Reads the hook payload (JSON) from stdin. Exit 2 sends the lint errors back to Claude so it
fixes them before continuing; exit 0 otherwise. Configured in .claude/settings.json, which
starts it through scripts/py so it does not depend on an activated venv.
Other agents have no such hook: the same lint runs for everyone in .githooks/pre-commit.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(VAULT / "scripts"))


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    file_path = (payload.get("tool_input") or {}).get("file_path") or ""
    if not file_path.endswith(".md"):
        return 0
    try:
        parts = Path(file_path).resolve().relative_to(VAULT).parts
    except ValueError:
        return 0  # outside the vault
    if parts[0] in {"core", "packs", "local", ".claude", ".agents"}:
        return 0  # base files, not notes

    sys.stderr.reconfigure(encoding="utf-8")
    try:
        import build_index
        from wiki_lint import lint
    except ImportError as exc:
        # Exit 1 is shown to the user without blocking: a lint that cannot run must not be silent.
        print(f"wiki_lint hook: import ไม่ได้ ({exc}) รัน sh scripts/setup.sh ก่อน (ต้องมี uv)", file=sys.stderr)
        return 1

    # Keep the map current for the next read: index.md is derived from the frontmatter just written.
    try:
        want = build_index.render(VAULT)
        index = VAULT / "index.md"
        if not index.is_file() or index.read_text(encoding="utf-8") != want:
            index.write_text(want, encoding="utf-8", newline="\n")
    except Exception as exc:  # a note with broken YAML must reach the lint below, not crash the hook
        print(f"wiki_lint hook: สร้าง index.md ไม่ได้ ({exc.__class__.__name__})", file=sys.stderr)

    errors = lint(VAULT)
    if not errors:
        return 0
    print(f"wiki_lint FAIL ({len(errors)} error) หลังแก้ {Path(file_path).name} — แก้ให้ผ่านก่อนทำงานต่อ:",
          file=sys.stderr)
    for err in errors:
        print(f"  {err}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
