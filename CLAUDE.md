# CLAUDE.md

กติกากลางอยู่ใน `AGENTS.md` และกติกาของ pack ที่เปิดอยู่ใน `AGENTS.packs.md` อ่านก่อนทุกครั้ง

@AGENTS.md
@AGENTS.packs.md

## เฉพาะ Claude Code
- Skills ใน `.claude/skills/` และ subagent ใน `.claude/agents/` สร้างจาก `core/` + pack ใน `wiki.yaml` + `local/` ด้วย `scripts/sync_skills.py`
  ห้ามแก้ตรงนั้น ให้แก้ต้นฉบับแล้วรันสคริปต์ (pre-commit และ post-merge รันให้ด้วย)
- Hook ใน `.claude/settings.json` รัน lint หลังเขียนไฟล์ `.md` ทุกครั้ง ถ้า lint ไม่ผ่านให้แก้ก่อนทำงานต่อ
  hook นี้ทำงานเฉพาะเมื่อเปิด session ที่ root ของ vault ถ้าเปิดจาก repo อื่นแล้วเพิ่ม vault ด้วย `--add-dir` ให้อ่าน vault ได้ แต่อย่าเขียนลง vault
- งานตรวจทานที่ต้องอิสระจากบทสนทนา (เช่น `reviewer` ของ pack quant) ให้เรียกเป็น subagent เสมอ
