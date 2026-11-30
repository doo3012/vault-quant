# AGENTS.md — กติกากลางของ LLM Wiki

ไฟล์นี้ใช้ร่วมกันทุก agent (Claude Code, Codex, Antigravity CLI ฯลฯ) อ่านให้จบก่อนแก้ไฟล์ใดๆ
แล้วอ่าน `AGENTS.packs.md` ต่อ ซึ่งรวมกติกาของ pack ที่ vault นี้เปิดใช้ (ดู `packs:` ใน `wiki.yaml`) และกติกาเฉพาะของ vault

## ภารกิจ
vault นี้คือ wiki ที่ LLM เป็นผู้เขียนและดูแล ส่วนคนเป็นผู้เลือกเอกสารและตั้งคำถาม
ความรู้ถูกรวบรวมครั้งเดียวตอน ingest แล้วสะสมต่อกัน ไม่ต้องอ่านเอกสารดิบใหม่ทุกครั้งที่ถาม
ทุกข้อสรุปต้องย้อนตรวจได้ว่ามาจากเอกสารไหน หน้าไหน หรือนาทีไหน

## Golden Rules
1. **`raw/` ห้ามแก้** ต้นฉบับ (PDF, ข้อความเต็ม, transcript) เก็บใน `raw/` เท่านั้น และไม่ commit ขึ้น git
   ใน git เก็บได้เฉพาะ metadata, ลิงก์ และโน้ตที่เขียนด้วยคำของเราเอง ห้ามคัดลอกย่อหน้าหรือตารางจากต้นฉบับ
2. **ทุก claim มีที่มา** เลขหน้า (PDF) · ชื่อหัวข้อ (เอกสาร HTML) · `[mm:ss]` (คลิป) และแยกประเภททุกข้อ:
   `fact` · `interpretation (ผู้เขียน)` · `interpretation (เรา)` · `open question`
   คำอธิบาย ความเห็น และคำทำนายของผู้เขียนเอกสารคือ interpretation ไม่ใช่ fact
3. **ห้ามเติมจากความจำของโมเดล** เขียนเฉพาะสิ่งที่อยู่ในต้นฉบับหรือใน vault ถ้า vault ไม่มีคำตอบ ให้บอกว่าไม่มีและบอกว่าต้อง ingest อะไรเพิ่ม
4. **LLM ไม่ใช่เครื่องคิดเลข และไม่ใช่เครื่อง OCR หลัก** ตัวเลขจากเอกสารคัดตามที่พิมพ์พร้อมหน่วยและที่มา ถ้าต้องคำนวณต่อ ให้สคริปต์คำนวณและแสดงคำสั่งที่ใช้
   PDF ที่มีชั้นข้อความให้ดึงข้อความด้วยสคริปต์ ไฟล์สแกนให้ใช้ OCR engine ก่อน ใช้โมเดลอ่านภาพเฉพาะหน้าที่ engine อ่านไม่ได้
   และบันทึก `text_origin` กับ `ocr_by` ใน source note (skill `ocr-source`) ตัวเลขจากหน้าที่ OCR ต้องเทียบกับภาพหน้ากระดาษก่อนนำไปใช้ต่อ
5. **ข้อมูลขัดกันให้บันทึกทั้งคู่** เอกสารใหม่ที่ขัดกับของเดิม ให้เขียนทั้งสองฝั่งพร้อมที่มาและวันที่เผยแพร่ ห้ามลบของเก่า ห้ามเลือกฝั่งเองโดยไม่เขียนเหตุผล
6. **ตรวจด้วยสคริปต์** ความถูกต้องของโครงสร้างตรวจด้วย `python scripts/wiki_lint.py` ไม่ใช้การกวาดตาของ AI
   ห้ามแก้เนื้อหาเพื่อให้ lint ผ่าน และห้าม commit ด้วย `--no-verify`
7. **เขียนทีละตัว อ่านพร้อมกันได้** งานที่แก้ vault (ingest, บันทึกผล, แก้ lint) ทำทีละงาน และ commit ก่อนเริ่มงานถัดไป
   เพื่อให้งานหลังเห็นสิ่งที่งานก่อนเขียน งานที่อ่านอย่างเดียว (ตอบคำถาม ตรวจทาน) รันหลาย agent หรือหลายโมเดลพร้อมกันได้
8. **บอกว่าใครเขียน** โน้ตที่ agent เขียนใส่ `model:` ใน frontmatter · ทุกงานที่แก้ vault เพิ่มหนึ่งบรรทัดใน `log.md` (ต่อท้ายเท่านั้น)
   · commit message ลงท้ายด้วย `[model: <ชื่อโมเดล>]`
9. **ห้ามแก้ไฟล์ที่สร้างจากสคริปต์** `index.md` · `AGENTS.packs.md` · `.claude/skills/` · `.claude/agents/` · `.agents/skills/`
   ให้แก้ต้นฉบับ (frontmatter ของโน้ต หรือไฟล์ใน `core/` `packs/` `local/`) แล้วรันสคริปต์ใหม่
10. **ส่วนของ base ห้ามแก้ใน vault** `core/` · `packs/` · `scripts/` · `AGENTS.md` · `CLAUDE.md` เป็นของ repo ฐาน
    ถ้า vault ต้องการกติกา ชนิดโน้ต หรือ skill เพิ่ม ให้ใส่ใน `local/` (ดู `local/README.md`) การแก้ส่วนของ base ทำที่ repo ฐานแล้วดึงลงมา

## โครงสร้าง
| ที่อยู่ | คืออะไร | ใครแก้ |
|---|---|---|
| `wiki.yaml` | ชื่อ vault และ pack ที่เปิดใช้ | vault |
| `raw/` | ต้นฉบับ (gitignored) | เพิ่มได้ ห้ามแก้ |
| `sources/` | source note 1 ไฟล์ต่อเอกสาร 1 ชิ้น: claim table พร้อมที่มา (`type: source`) | agent |
| `concepts/` | หน้ารวมความรู้ 1 เรื่องต่อ 1 ไฟล์ สังเคราะห์จากทุก source (`type: concept`) | agent |
| `articles/` | บทความอ่านเข้าใจ: อธิบายเอกสาร · รายงานงานของเรา · คำตอบที่เก็บไว้จาก `ask-wiki` (`type: article`) | agent |
| `projects/` | หน้าศูนย์กลางของแต่ละโปรเจกต์ (`type: project`) | agent + คน |
| โฟลเดอร์ของ pack | ดู `AGENTS.packs.md` | agent |
| `index.md` | แผนที่ของ vault หนึ่งบรรทัดต่อโน้ต สร้างจาก `summary` ใน frontmatter | สคริปต์ |
| `log.md` | บันทึกงานเรียงตามเวลา ต่อท้ายเท่านั้น | agent |
| `core/` `packs/` `scripts/` `pyproject.toml` `uv.lock` | กติกา schema skill template สคริปต์ และ environment ของ base | repo ฐาน |
| `local/` | ส่วนขยายของ vault นี้ | vault |

โน้ตแต่ละชนิดอยู่ในโฟลเดอร์ของตัวเองโดยตรง ไม่มีโฟลเดอร์ย่อย ชื่อไฟล์ไม่ซ้ำกันทั้ง vault (wikilink อ้างด้วยชื่อไฟล์)

## หลายโปรเจกต์ใน vault เดียว
โปรเจกต์เป็นป้ายกำกับ ไม่ใช่โฟลเดอร์ แต่ละโปรเจกต์มีหน้า `projects/<ชื่อ>.md` และโน้ตที่เป็นงานของโปรเจกต์ใส่ `project: <ชื่อ>`
- ความรู้ (source, paper, concept, หน้ารวมของ pack) ใช้ร่วมกันทุกโปรเจกต์ ไม่ต้องติดป้าย
- การทดลอง การตัดสินใจ และบทความของเรา ติดป้ายเสมอ
- เลข id ของงาน (เช่น `H-001`, `E-001`, `EV-001`) นับต่อเนื่องทั้ง vault ไม่แยกตามโปรเจกต์
- โค้ดที่รันจริงของโปรเจกต์อยู่ใน repo โค้ดนอก vault · สคริปต์ที่ผลิตตัวเลขใน vault อยู่ใน `scripts/` ของ vault

## Schema
frontmatter เป็น key ระดับบนสุดเท่านั้น (flat) ห้ามซ้อน object เพราะ Obsidian Properties/Bases ใช้ไม่ได้
field ที่บังคับและค่าที่อนุญาตอยู่ใน `core/schema.yaml` + `packs/<pack>/schema.yaml` + `local/schema.yaml` · template อยู่ในโฟลเดอร์ `templates/` ของแต่ละ layer
field เสริมของทุกชนิด: `summary` · `project` · `model` · `as_of`

## ขั้นตอนมาตรฐาน (ใช้ได้กับทุก agent)
skill เป็น Markdown ธรรมดา Claude Code เรียกเป็น `/ชื่อ` จาก `.claude/skills/` · agent อื่นอ่านจาก `.agents/skills/`
- `ingest` อ่านเอกสารทั่วไป 1 ชิ้น → source note → อัปเดต concept → log (ขั้นปิดงานร่วมของทุก ingest อยู่ใน `core/ingest-common.md`)
- `ocr-source` เตรียมข้อความจาก PDF สแกนก่อน ingest: ตรวจ → OCR engine → โมเดลอ่านเฉพาะหน้าที่จำเป็น → เทียบตัวเลข (เขียนเฉพาะใน `raw/`)
- `ask-wiki` ตอบจาก vault เท่านั้น เริ่มจาก `index.md` ทุกประโยคมีลิงก์และที่มา
- `wiki-lint` ตรวจ vault ด้วยสคริปต์และแก้ปัญหาโครงสร้าง
- skill ของ pack ดูใน `AGENTS.packs.md`

ลำดับอ่านตอนเริ่ม session: `AGENTS.md` → `AGENTS.packs.md` → `index.md` → 20 บรรทัดท้ายของ `log.md`

## ก่อนจบงานที่แก้ vault
```bash
python scripts/build_index.py     # สร้าง index.md ใหม่
python scripts/wiki_lint.py       # ต้องไม่มี error
git status --short                # ต้องไม่มีไฟล์จาก raw/
```
pre-commit hook รันสามอย่างนี้ซ้ำให้ทุก agent (ติดตั้งด้วย `sh scripts/setup.sh`)
environment ของ vault อยู่ที่ `.venv` จัดการด้วย uv (`pyproject.toml` + `uv.lock`) คำสั่ง `python scripts/...` ใน skill ทุกตัว
ให้รันเป็น `uv run python scripts/...` หรือ `sh scripts/py scripts/...` ถ้ายังไม่ได้ activate `.venv` ห้ามติดตั้ง package ด้วย pip ลงเครื่องโดยตรง
ต้องการ package เพิ่มให้บอกผู้ใช้ (dependency ของ base แก้ที่ repo ฐาน)

## ภาษา
เขียนตาม `language` ใน `wiki.yaml` (ค่าเริ่มต้นภาษาไทย) คงศัพท์เทคนิคเป็นภาษาอังกฤษ ไฟล์ทั้งหมดใช้ชื่อ kebab-case ภาษาอังกฤษ
