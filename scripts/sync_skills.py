"""Generate the files agents actually load, from the active layers (core + packs in wiki.yaml + local).

Sources (edit these):   <layer>/skills/<name>/SKILL.md · <layer>/agents/<name>.md · <layer>/AGENTS.md
Generated (never edit): .claude/skills/<name>/SKILL.md   Claude Code skills
                        .claude/agents/<name>.md         Claude Code subagents
                        .agents/skills/<name>/SKILL.md   other Agent Skills tools (Codex, Antigravity CLI ...);
                                                         subagents become skills there
                        AGENTS.packs.md                  rules of the active packs + local, in one file

A later layer overrides an earlier one with the same skill name (local > packs > core).
Only files carrying the generated marker are ever overwritten or removed, so a skill written by hand
into .claude/skills/ is left alone (prefer local/skills/, which also reaches the other agents).

Usage: python scripts/sync_skills.py [--vault PATH] [--check]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wikilib import ROOT, layers  # noqa: E402

MARKER = "สร้างด้วย scripts/sync_skills.py"
NOTICE = "<!-- " + MARKER + " จาก {src} ห้ามแก้ไฟล์นี้ตรงๆ ให้แก้ต้นฉบับแล้วรันสคริปต์ใหม่ -->\n"

# Claude Code-only wording -> wording any agent can follow.
REPLACE = [
    ("`$ARGUMENTS`", "argument ที่ผู้ใช้พิมพ์ต่อจากชื่อ skill"),
    ("เรียก subagent `reviewer` ให้ตรวจ",
     "ใช้ skill `reviewer` ใน session ใหม่ที่ไม่มีบทสนทนาก่อนหน้า (ถ้าทำได้ให้ใช้โมเดลคนละตัวกับที่รัน experiment) ให้ตรวจ"),
]


def _split(text: str) -> tuple[str, str]:
    end = text.index("\n---", 3) + len("\n---\n")
    return text[:end], text[end:]


def for_claude(text: str, src: str) -> str:
    head, body = _split(text)
    return head + NOTICE.format(src=src) + body


def for_others(text: str, src: str) -> str:
    head, body = _split(text)
    head = "".join(line for line in head.splitlines(keepends=True) if not line.startswith("tools:"))  # subagent-only
    for old, new in REPLACE:
        body = body.replace(old, new)
    return head + NOTICE.format(src=src) + body


def expected(vault: Path, packs: list[str] | None = None) -> dict[Path, str]:
    out: dict[Path, str] = {}
    rules = []
    for name, path in layers(vault, packs):
        for skill in sorted(path.glob("skills/*/SKILL.md")):
            src = f"{path.name if name in ('core', 'local') else 'packs/' + name}/skills/{skill.parent.name}/SKILL.md"
            text = skill.read_text(encoding="utf-8")
            out[vault / ".claude" / "skills" / skill.parent.name / "SKILL.md"] = for_claude(text, src)
            out[vault / ".agents" / "skills" / skill.parent.name / "SKILL.md"] = for_others(text, src)
        for agent in sorted(path.glob("agents/*.md")):
            src = f"{path.name if name in ('core', 'local') else 'packs/' + name}/agents/{agent.name}"
            text = agent.read_text(encoding="utf-8")
            out[vault / ".claude" / "agents" / agent.name] = for_claude(text, src)
            out[vault / ".agents" / "skills" / agent.stem / "SKILL.md"] = for_others(text, src)
        if name != "core" and (path / "AGENTS.md").is_file():
            rules.append((name, (path / "AGENTS.md").read_text(encoding="utf-8").strip()))

    body = "# AGENTS.packs.md\n\n" + NOTICE.format(src="AGENTS.md ของ pack ที่เปิดใน wiki.yaml และ local/")
    if rules:
        body += "".join(f"\n<!-- ===== {name} ===== -->\n\n{text}\n" for name, text in rules)
    else:
        body += "\nvault นี้ยังไม่ได้เปิด pack และยังไม่มีกติกาใน `local/AGENTS.md` ใช้กติกากลางใน `AGENTS.md` อย่างเดียว\n"
    out[vault / "AGENTS.packs.md"] = body
    return out


def generated(vault: Path) -> set[Path]:
    """Files on disk that this script wrote earlier (they carry the marker)."""
    found = set()
    for pattern in (".claude/skills/*/SKILL.md", ".claude/agents/*.md", ".agents/skills/*/SKILL.md"):
        for path in vault.glob(pattern):
            if MARKER in path.read_text(encoding="utf-8"):
                found.add(path)
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="ไม่เขียนไฟล์ แค่ตรวจว่าตรงกับต้นฉบับ")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console prints Thai
    vault = args.vault.resolve()

    want = expected(vault)
    stale = [p for p, t in want.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    blocked = [p for p in stale if p.exists() and p.name != "AGENTS.packs.md"
               and MARKER not in p.read_text(encoding="utf-8")]
    extra = sorted(generated(vault) - set(want))
    rel = lambda p: p.relative_to(vault).as_posix()  # noqa: E731

    for p in blocked:
        print(f"SKIP  {rel(p)} เขียนด้วยมือ (ไม่มี marker) ชื่อซ้ำกับ skill ใน layer ย้ายไป local/skills/ หรือเปลี่ยนชื่อ")
    stale = [p for p in stale if p not in blocked]

    if args.check:
        for p in stale + extra:
            print(f"OUT OF DATE  {rel(p)}")
        print("OK" if not stale and not extra else "รัน python scripts/sync_skills.py")
        return 1 if stale or extra else 0

    for p in stale:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(want[p], encoding="utf-8", newline="\n")
        print(f"WROTE  {rel(p)}")
    for p in extra:
        p.unlink()
        if p.name == "SKILL.md" and not any(p.parent.iterdir()):
            p.parent.rmdir()
        print(f"REMOVED  {rel(p)}")
    skills = sorted({p.parent.name for p in want if p.parts[-4:-2] == (".claude", "skills")})
    print(f"{len(skills)} skills: {', '.join(skills)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
