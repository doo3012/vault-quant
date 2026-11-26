# ขั้นตอนเพิ่มหลัง ingest ของ pack quant

ทำหลังเขียน source note (paper หรือเอกสารบริษัท) ตามที่ `core/ingest-common.md` ข้อ 3 เรียก

## 1. แก่นของเอกสาร → `atoms/<id>.json` (ใช้วาดแผนที่ใน dashboard)
เขียน `atoms/<id>.json` (`<id>` = citekey หรือ source-id):
```json
{ "source": "<id>", "made_by": "<agent> · <วันที่>",
  "atoms": [ { "claim": 1, "label": "ข้อความสั้นไม่เกิน 40 ตัวอักษร", "concepts": ["concept-id"] } ],
  "edges": [ { "from": 1, "to": "<id อื่น>#3", "rel": "supports", "reason": "เชื่อมเพราะอะไร หนึ่งบรรทัด" } ] }
```
- `claim` คือเลขแถวใน claim table ของ source note (ต้องมีแถวนั้นจริง) ข้อความเต็มและที่มา dashboard อ่านจาก claim table เอง ไม่ต้องคัดลอก
- `from` / `to` เป็นเลข claim ในเอกสารนี้ · `"<id อื่น>#<เลข>"` · หรือ id ของ hypothesis
- `rel` ใช้ได้แค่: `supports` · `differs` · `contradicts` · `explains` · `questions` · `updates` · `leads-to`
- เชื่อมเฉพาะที่อ่านแล้วเห็นจริงในเอกสารทั้งสองชิ้น ถ้าไม่แน่ใจไม่ต้องใส่ · ตัวเลขต่างกันให้เขียนทั้งสองค่าใน `reason`
- `concept-id` ต้องเป็นชื่อไฟล์ของหน้าใน `concepts/` (หน้าที่อัปเดตใน `core/ingest-common.md` ข้อ 2)
  แล้วลงทะเบียนใน `atoms/_concepts.json` (`"concept-id": "ชื่อภาษาไทย"`, ถ้ายังไม่มีไฟล์ให้สร้างเป็น `{}` ก่อน) ใช้ id เดิมถ้ามีแล้ว
  lint จะเตือนเมื่อ id ใน `_concepts.json` ไม่มีหน้า concept
- ตรวจด้วย `cd packs/quant/dashboard && npm run index` ต้องไม่มีบรรทัด `atoms ไม่ผ่าน` (ข้ามได้ถ้ายังไม่ได้ติดตั้ง dashboard)

## 2. hypothesis ที่เกี่ยวข้อง
แก้ได้เฉพาะส่วน `## ทำไมถึงคิดว่าน่าจะใช้ได้ (กลไก)` หรือเพิ่มบรรทัดหมายเหตุ
**ห้ามแตะส่วน Pre-registration และ `kill_criteria`** ถ้าเอกสารใหม่ทำให้อยากเปลี่ยน signal ให้เสนอเป็น hypothesis ใหม่ (`status: idea`)

## 3. เสนอไอเดียวิจัยต่อ
เสนอไอเดีย 1–3 ข้อจากสิ่งที่เพิ่งอ่าน แต่ละข้อมีคำถามวิจัย ที่มา (claim ไหน) และทำไมน่าสนใจ แล้ว **ถามผู้ใช้ก่อน** ว่าจะเก็บข้อไหน
และเป็นของโปรเจกต์ไหน ข้อที่เก็บเขียนเป็น `hypotheses/H-xxx.md` จาก `packs/quant/templates/Hypothesis.md` ด้วย `status: idea`
(id ถัดไป นับรวมทั้ง vault ไม่แยกตามโปรเจกต์) ใส่ `project`, `summary`, `source_papers` หรือลิงก์เอกสาร และหัวข้อ "ขั้นต่อไป" เป็น checklist `- [ ]`
ยังไม่ต้องเติม signal หรือ kill criteria (เติมตอนจดสมมติฐานก่อนทดสอบ) แล้วลิงก์ hypothesis ใหม่จากหน้า `projects/<project>.md`
