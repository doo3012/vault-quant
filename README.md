# llm-wiki-base

ฐานกลางสำหรับสร้าง LLM Wiki หลาย vault: คลังความรู้เป็นไฟล์ Markdown ที่ AI agent เป็นผู้เขียนและดูแล
ทุกข้อสรุปตรวจย้อนกลับถึงหน้า หัวข้อ หรือนาทีของต้นฉบับได้ เปิดอ่านได้ใน Obsidian

- **แกนกลางเดียว หลายโดเมน** กติกา schema และ skill กลางอยู่ใน `core/` ของเฉพาะโดเมนอยู่ใน `packs/` แต่ละ vault เลือก pack ใน `wiki.yaml`
- **schema เป็นข้อมูล ไม่ใช่โค้ด** เพิ่มชนิดโน้ตด้วยไฟล์ YAML ไม่ต้องแก้ lint
- **ทุก agent ผ่านด่านเดียวกัน** lint รันใน git pre-commit จึงใช้ได้กับ Claude Code, Codex และ agent อื่น
- **หลายโปรเจกต์ใน vault เดียว** ด้วย field `project:` และหน้า `projects/`
- **ดึงอัปเดตจากฐานได้โดยแทบไม่มี conflict** เพราะ vault แก้เฉพาะ `wiki.yaml`, `local/` และเนื้อหาของตัวเอง

## Pack ที่มี

| Pack | สำหรับ | เพิ่มอะไร |
|---|---|---|
| `papers` | paper วิชาการ | `papers/` · skill `find-paper`, `ingest-paper` |
| `quant` | งานวิจัย quant และการลงทุน | `companies/` `hypotheses/` `experiments/` `factors/` `facts/` `atoms/` · skill `find-source`, `ingest-source`, `log-experiment` · subagent `reviewer` · dashboard |
| `ai-engineering` | งานสร้างระบบด้วย LLM | `evals/` `decisions/` · skill `log-eval` |

`core` (เปิดเสมอ): `sources/` `concepts/` `articles/` `projects/` · skill `ingest`, `ocr-source`, `ask-wiki`, `wiki-lint`

## สร้าง vault ใหม่จากฐานนี้

สร้าง repo ว่างบน GitHub ก่อน (ตัวอย่าง `vault-quant`, private) แล้ว:

```bash
git clone https://github.com/doo3012/llm-wiki-base vault-quant
cd vault-quant
git remote rename origin upstream                 # ฐาน = upstream (ดึงอย่างเดียว)
git remote set-url --push upstream DISABLED       # กัน push เนื้อหาของ vault กลับเข้าฐาน
git remote add origin https://github.com/doo3012/vault-quant
```

แก้ `wiki.yaml`:

```yaml
name: vault-quant
packs: [papers, quant]
```

```bash
sh scripts/setup.sh        # .venv ด้วย uv + dependency ของ pack ที่เปิด + git hooks + skill + index.md
git add -A && git commit -m "init vault-quant: packs papers, quant"
git push -u origin main
```

จากนั้นเปิด Obsidian ที่โฟลเดอร์นี้ และเปิด agent ที่ root ของ vault (เช่น `claude`) พิมพ์ `/` ต้องเห็น skill ของ core และของ pack ที่เปิด

ต้องมี [uv](https://docs.astral.sh/uv/) (`brew install uv`) environment อยู่ที่ `.venv` กำหนดด้วย `pyproject.toml` และ `uv.lock`
dependency ของแต่ละ pack เป็น extra ชื่อเดียวกับ pack รันสคริปต์ด้วย `uv run python scripts/<ชื่อ>.py`

## ดึงอัปเดตจากฐาน

```bash
git fetch upstream && git merge upstream/main
```

post-merge hook สร้าง skill และ index ใหม่ให้ตรงกับต้นฉบับชุดใหม่ ถ้ามีไฟล์เปลี่ยนให้ commit ต่อ
ถ้า `pyproject.toml` หรือ `uv.lock` เปลี่ยน ให้รัน `sh scripts/setup.sh` อีกครั้ง

## ใช้งานประจำวัน

```
/ingest <ไฟล์หรือ URL>      เอกสารทั่วไป → source note → อัปเดต concept → log
/ocr-source <ไฟล์ PDF>      PDF สแกน → ข้อความพร้อมเลขหน้า (engine ก่อน โมเดลเฉพาะหน้าที่จำเป็น)
/ask-wiki <คำถาม>           ตอบจาก vault เท่านั้น ทุกประโยคมีที่มา
/wiki-lint                  ตรวจและแก้ปัญหาโครงสร้าง
```

skill ของ pack ดูใน `AGENTS.packs.md` หลังเปิด pack · ขั้นปิดงานร่วมของทุก ingest อยู่ใน `core/ingest-common.md`

**หลักการทำงานกับหลาย agent:** งานที่แก้ vault ทำทีละงานแล้ว commit · งานที่อ่านอย่างเดียว (ถาม ตรวจทาน) รันหลายโมเดลพร้อมกันได้

## หลายโปรเจกต์ใน vault เดียว

1. สร้าง `projects/<ชื่อ>.md` จาก `core/templates/Project.md` (เช่น `projects/statistical-arbitrage.md`)
2. โน้ตที่เป็นงานของโปรเจกต์ (hypothesis, eval, บทความของเรา) ใส่ `project: <ชื่อ>` · lint ตรวจว่ามีหน้าโปรเจกต์จริง
3. ความรู้ (source, paper, concept) ใช้ร่วมกัน ไม่ต้องติดป้าย

แยก vault เมื่อ schema หรือ skill ใช้ร่วมกันไม่ได้ หรือสิทธิ์เข้าถึงข้อมูลต่างกัน · โค้ดที่รันจริงอยู่ใน repo โค้ดของโปรเจกต์ นอก vault

## โครงสร้าง repo

| ที่อยู่ | คืออะไร |
|---|---|
| `AGENTS.md` · `CLAUDE.md` | กติกากลางที่ agent ทุกตัวอ่านก่อนทำงาน |
| `AGENTS.packs.md` | กติกาของ pack ที่เปิด + `local/AGENTS.md` (สร้างจากสคริปต์) |
| `wiki.yaml` | ชื่อ vault, pack ที่เปิด, ภาษา |
| `core/` | `schema.yaml` · `skills/` · `templates/` · `examples/` (ตัวอย่างรูปแบบ เนื้อหาสมมติ) · `ingest-common.md` |
| `packs/<pack>/` | `schema.yaml` · `AGENTS.md` · `skills/` · `agents/` · `templates/` · `lint_rules.py` · `after-ingest.md` · `scripts/` (dependency ของ pack เป็น extra ใน `pyproject.toml`) |
| `local/` | ส่วนขยายของ vault (ดู `local/README.md`) |
| `scripts/` | `wiki_lint.py` · `build_index.py` · `sync_skills.py` · `source_to_text.py` · `pdf_ocr.py` · `crop_figure.py` · `lint_hook.py` · `setup.sh` · `py` |
| `.githooks/` | `pre-commit` (sync + index + lint) · `post-merge` (sync + index) |
| `.claude/` · `.agents/` | skill ที่ agent โหลดจริง (สร้างจากสคริปต์ ห้ามแก้ตรง) · hook ของ Claude Code |
| `index.md` · `log.md` | แผนที่ของ vault (สร้างจากสคริปต์) · บันทึกงานเรียงตามเวลา |

เนื้อหาของ vault (`sources/` `concepts/` ... และ `raw/` ที่ไม่ commit) สร้างขึ้นเมื่อเริ่มใช้งาน ฐานนี้ไม่มีเนื้อหา

## ใช้กับ Orca (ไม่บังคับ)

`orca.yaml` ที่ root แชร์โฟลเดอร์ที่ git ไม่เก็บ (`raw/pdf` `raw/sources` `assets` `data` `.venv`) ให้ทุก worktree ที่ Orca สร้าง
ต้นฉบับและผล OCR จึงมีชุดเดียว ตั้ง setup script ของ repo ใน Orca (Settings → Repository) เป็น `sh scripts/setup.sh`
vault ควรมี workspace ที่เขียนได้ตัวเดียว (checkout หลักบน `main`) ตามกติกา "เขียนทีละตัว" · workspace อื่นใช้กับงานอ่านอย่างเดียว

OCR ต้องมี Tesseract ในเครื่อง: macOS `brew install tesseract tesseract-lang` (ตัว `ocrmypdf` ติดตั้งผ่าน `pyproject.toml`)

## ขยาย

- **เฉพาะ vault เดียว:** ใส่ใน `local/` (กติกา ชนิดโน้ต skill lint) ไม่ต้องแตะไฟล์ของฐาน
- **pack ใหม่:** สร้าง `packs/<ชื่อ>/` ใน repo ฐาน อย่างน้อยมี `schema.yaml` และ `AGENTS.md` แล้วเพิ่มชื่อใน `wiki.yaml` ของ vault ที่จะใช้

## พัฒนาฐาน

```bash
sh scripts/setup.sh
uv sync --all-extras                              # dependency ของทุก pack
uv run pytest
uv run python scripts/sync_skills.py --check
```

## เครดิตและ License

MIT · pack `papers` และ `quant` รวมถึง lint, dashboard และแนวทาง Golden Rules ดัดแปลงจาก
[wiki-research-starter](https://github.com/Migchw/wiki-research-starter) ของ Migchw (MIT) ซึ่งใช้ประกอบ Module 11 · Quant Bootcamp (QuantCU × QuantCorner)
แนวคิด LLM Wiki มาจาก Andrej Karpathy

เนื้อหาใน repo นี้เพื่อการศึกษา ไม่ใช่คำแนะนำการลงทุน
