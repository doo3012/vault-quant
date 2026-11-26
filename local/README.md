# local/ : ส่วนขยายของ vault นี้

โฟลเดอร์นี้เป็นของ vault ไม่ใช่ของ base (base มีแค่ไฟล์นี้) จึงแก้ได้เต็มที่โดยไม่ชนกับการดึงอัปเดตจาก upstream
ทำงานเหมือน pack ที่เปิดอยู่เสมอ และทับ core กับ pack ได้เมื่อชื่อซ้ำ

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `local/AGENTS.md` | กติกาเพิ่มของ vault นี้ (ถูกรวมเข้า `AGENTS.packs.md`) |
| `local/schema.yaml` | ชนิดโน้ตใหม่ หรือเพิ่ม required / ค่า enum ให้ชนิดเดิม รูปแบบเดียวกับ `core/schema.yaml` |
| `local/skills/<ชื่อ>/SKILL.md` | skill ของ vault นี้ (ชื่อซ้ำกับของ core หรือ pack = ใช้ของ local แทน) |
| `local/agents/<ชื่อ>.md` | subagent ของ vault นี้ |
| `local/templates/` | template ของชนิดโน้ตที่เพิ่ม |
| `local/lint_rules.py` | กติกา lint ที่ต้องเขียนเป็นโค้ด: `check(notes, vault, schema) -> (errors, warnings)` ดูตัวอย่างใน `packs/quant/lint_rules.py` |
| `local/after-ingest.md` | ขั้นตอนเพิ่มหลัง ingest ทุกครั้ง |

แก้แล้วรัน `python scripts/sync_skills.py` (pre-commit รันให้อีกรอบ)
ถ้าส่วนขยายใช้ได้กับ vault อื่นด้วย ให้ย้ายไปเป็น pack ใน repo base แทน
