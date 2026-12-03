# AGENTS.packs.md

<!-- สร้างด้วย scripts/sync_skills.py จาก AGENTS.md ของ pack ที่เปิดใน wiki.yaml และ local/ ห้ามแก้ไฟล์นี้ตรงๆ ให้แก้ต้นฉบับแล้วรันสคริปต์ใหม่ -->

<!-- ===== papers ===== -->

## Pack: papers (paper วิชาการ)

เพิ่มโฟลเดอร์ `papers/` (source note 1 ไฟล์ต่อ 1 paper, `type: paper`) และคิว `reading-list.md` ที่ root ของ vault

- อ้าง paper ได้เมื่อ metadata ผ่าน `find-paper` แล้วเท่านั้น (ตรวจกับ Crossref และ OpenAlex) ชื่อ paper หรือ DOI ที่ได้จาก LLM
  บทความ หรือ slide ยังไม่ถือว่ามีอยู่จริงจนกว่าจะตรวจ
- ห้ามเก็บ PDF หรือข้อความเต็มของ paper ที่มีลิขสิทธิ์ใน git เก็บใน `raw/pdf/` (gitignored) เก็บได้เฉพาะ metadata, DOI และโน้ตของเราเอง
- ทุกข้อเท็จจริงจาก paper ต้องตรวจกับต้นฉบับและใส่เลขหน้าที่พิมพ์บนหน้ากระดาษ ถ้าอ่านได้แค่ abstract ให้ตั้ง
  `verified_against: abstract` (และ `basis: abstract` ในบทความ) แล้วเขียนเฉพาะสิ่งที่ abstract รองรับ
- งานอื่นที่ paper อ้างถึง ให้เขียนว่าเราอ้างผ่าน paper นี้ ถ้ายังไม่ได้อ่านต้นฉบับของงานนั้น
- เขียนด้วยคำของเราเอง ห้ามคัดลอกย่อหน้าหรือตารางจาก paper ปิดท้ายบทความด้วยเครดิตและ DOI

skill: `find-paper` (ตรวจว่ามีจริง หาฉบับที่อ่านได้ฟรี) → `ingest-paper` (source note + บทความอธิบาย)
สถานะ: `paper (queued → ingested → reviewed)`

<!-- ===== quant ===== -->

## Pack: quant (งานวิจัย quant และการลงทุน)

vault ที่เปิด pack นี้เป็น **หน่วยความจำของกระบวนการวิจัย**: นอกจากความรู้จากเอกสาร ยังบันทึกว่าลองอะไรไปแล้วกี่ครั้งและผลเป็นอย่างไร
ใช้คู่กับ pack `papers` ดัดแปลงจาก wiki-research-starter (Module 11 · Quant Bootcamp)

### กติกาของ pack quant
1. **LLM ไม่ใช่เครื่องคิดเลข**: ตัวเลขผล backtest ต้องมาจากสคริปต์เท่านั้น (`packs/quant/scripts/` หรือ `scripts/test_*.py` ของ vault)
   ห้ามเขียนตัวเลขเองหรือประมาณ ตัวเลขจาก filing ที่จะใช้ต่อ (เทียบข้ามงวด คำนวณอัตราส่วน) ต้องผ่าน `packs/quant/scripts/validate_facts.py` ก่อน
2. **Pre-register ก่อนทดสอบ**: hypothesis ต้องมี `signal`, `universe`, `in_sample`, `out_of_sample`, `expected_sign`, `kill_criteria`,
   `test_script` และ `status: preregistered` ก่อนรัน experiment แรก ห้ามแก้ `kill_criteria` หลังเห็นผล
3. **ทุกการรันคือ 1 trial**: ทุก experiment ต้องมีไฟล์ใน `experiments/` แม้ผลจะแย่ ห้ามลบ experiment ที่ล้มเหลว
   จำนวน trial นับ **รวมทั้ง vault** (`python packs/quant/scripts/trial_count.py`) เพราะ t-stat ต้องเทียบกับทุกครั้งที่ลอง
   ไม่ใช่เฉพาะของ hypothesis หรือโปรเจกต์เดียว id ของ hypothesis (`H-xxx`) และ experiment (`E-xxx`) จึงนับต่อเนื่องทั้ง vault
4. **Graveyard เป็นสถานะ**: hypothesis ที่ไม่รอดให้ตั้ง `status: rejected` พร้อม `rejected_reason` ห้ามลบไฟล์
5. **ระวัง look-ahead จาก LLM**: ห้ามให้ LLM "ทำนาย" หรือให้คะแนนข้อมูลในอดีตแล้วนำไป backtest เพราะ training data รู้อนาคตของช่วงนั้นแล้ว
6. **คำพูดของผู้บริหารไม่ใช่ fact**: ในเอกสารบริษัท คำอธิบาย คาดการณ์ และ guidance คือ `interpretation (บริษัท)`
   `published` ของเอกสารบริษัทคือวันที่เผยแพร่ ไม่ใช่วันสิ้นงวด (ใช้กัน look-ahead)
7. **ห้ามพิมพ์ตัวเลขผล backtest ในบทความ**: ใช้ code block ` ```ledger ` ตามด้วย id ของ hypothesis แล้ว dashboard แสดงตารางผลล่าสุดให้เอง
8. **ติดป้ายโปรเจกต์**: hypothesis ทุกไฟล์ใส่ `project:` (ชื่อไฟล์ใน `projects/`) experiment สืบทอดโปรเจกต์จาก hypothesis ที่ลิงก์
9. **Reviewer ต้องอิสระ**: ตรวจ experiment ทุกชิ้นด้วย `reviewer` ก่อนเปลี่ยน `reviewer_verdict` และก่อน promote เป็น factor
   reviewer ทำงานจากไฟล์เท่านั้น ใน context ที่ไม่มีบทสนทนาของการรัน (Claude Code: subagent · agent อื่น: session ใหม่)
   ถ้าทำได้ให้ใช้โมเดลคนละตัวกับที่รัน experiment

### โครงสร้างที่ pack นี้เพิ่ม
| โฟลเดอร์ | เก็บอะไร |
|---|---|
| `sources/` | (ชนิดของ core) เพิ่ม source note ของเอกสารบริษัท: 56-1 · 10-K · 10-Q · MD&A · shareholder letter · transcript ต้องมี `company` และ `period` |
| `companies/` | หน้าบริษัท 1 ไฟล์ต่อ 1 บริษัท ชื่อไฟล์คือ ticker รวมสิ่งที่รู้จากหลาย source (`type: company`) |
| `hypotheses/` | สมมติฐานที่ทดสอบได้ (`type: hypothesis`) |
| `experiments/` | ผล backtest 1 ไฟล์ต่อ 1 รัน (`type: experiment`) |
| `factors/` | factor ที่ผ่าน Reviewer แล้ว (`type: factor`) |
| `facts/` | ตัวเลขจาก filing ที่ผ่าน validator แล้ว (JSON) · `facts/runs/` เก็บ candidate จาก LLM ทุกรอบ |
| `atoms/` | แก่นของเอกสารแต่ละชิ้น (JSON) ใช้วาดแผนที่ใน dashboard |
| `scripts/test_*.py` | สคริปต์ทดสอบของ hypothesis ใน vault นี้ (ต้องอยู่ใน vault เพราะ `test_script` เป็นส่วนหนึ่งของ pre-registration) |
| `packs/quant/dashboard/` | Research Desk (React + Vite) อ่าน vault อย่างเดียว: `cd packs/quant/dashboard && npm install && npm run dev` |

### skill
`find-source` (หาเอกสารบริษัทหรือคลิป เก็บใน `raw/sources/` จดคิวใน `source-list.md`) → `ingest-source` (source note + บทความ + หน้าบริษัท)
→ hypothesis (`idea → preregistered → testing → promoted | rejected`) → `log-experiment` (รัน 1 trial → `reviewer` → ตัดสินตาม kill criteria) → `factor`

โค้ดที่รันจริง (bot ส่งคำสั่ง ตัวเก็บข้อมูล) อยู่ใน repo โค้ดของโปรเจกต์ นอก vault · ลิงก์ไว้ใน `code_repo` ของหน้า `projects/`

> เนื้อหาใน vault นี้เพื่อการศึกษา ไม่ใช่คำแนะนำการลงทุน

<!-- ===== local ===== -->

## Local: vault-quant

### Hypothesis template และ deviation
- hypothesis ใหม่ทุกไฟล์สร้างจาก `local/templates/Hypothesis.md` แทน `packs/quant/templates/Hypothesis.md`
  (ที่ skill หรือขั้นตอนของ pack ระบุ template ของ pack ให้ใช้ของ local แทน) · ต่างจากของ pack ตรงที่เพิ่มหัวข้อ `## Deviations จาก pre-registration`
- ถ้าข้อมูลหรือการรันจริงต่างจาก Pre-registration (เช่น ข้อมูลขาดคอลัมน์ที่ระบุไว้) ห้ามแก้ส่วน Pre-registration หรือ frontmatter
  ให้บันทึกเป็นข้อ `D-n` ในหัวข้อ Deviations **ก่อน** รัน trial ที่ได้รับผล ตามรูปแบบใน template พร้อมจำนวน trial ทั้ง vault ตอนบันทึก
- deviation ใช้ได้เฉพาะกับรายละเอียดการปฏิบัติ ถ้าต้องเปลี่ยน signal, ช่วงเวลา, kill criteria หรืองบ trial ให้ตั้ง hypothesis ใหม่ (`status: idea`)
- ตัวอย่างที่ใช้งานจริง: [[H-001]] D-1 (ข้อมูลไม่มี delisting return)
