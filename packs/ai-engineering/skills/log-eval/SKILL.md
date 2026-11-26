---
name: log-eval
description: บันทึกการวัดผล (eval) 1 รันของระบบ LLM ลง evals/ จากผลของสคริปต์ ตรวจว่า question, dataset, metric กำหนดไว้ก่อนรัน แล้วลิงก์เข้าหน้าโปรเจกต์ ใช้เมื่อผู้ใช้สั่ง /log-eval หรือขอ "บันทึกผล eval", "รัน eval แล้วเก็บผล"
argument-hint: <EV-xxx ที่ status เป็น planned | คำถามที่จะวัด>
---

# /log-eval

Argument: `$ARGUMENTS` · อ่าน `AGENTS.md` และ `AGENTS.packs.md` ก่อน **ห้ามเขียนหรือประมาณตัวเลขผลเอง**

## 1. กำหนดก่อนวัด
- ถ้ายังไม่มีไฟล์ eval ให้สร้าง `evals/EV-xxx.md` จาก `packs/ai-engineering/templates/Eval.md` (id ถัดไป นับรวมทั้ง vault) ด้วย `status: planned`
  เติม `project`, `question`, `dataset`, `metric` (รวมเกณฑ์ผ่าน), `system_under_test` แล้ว **ให้ผู้ใช้ยืนยันก่อนรัน**
- ถ้าเคยมี eval ของ `question` เดียวกัน ให้บอกผู้ใช้ว่ารันไปแล้วกี่ครั้ง และตั้ง `run_no` ถัดไป
  การรันซ้ำหลายครั้งแล้วเลือกครั้งที่ดีที่สุดทำให้ผลดูดีเกินจริง
- ตรวจว่า `dataset` ไม่ใช่ชุดที่ใช้ปรับ prompt ถ้าใช่ให้เตือนผู้ใช้และบันทึกในหัวข้อ "ข้อจำกัดที่รู้อยู่แล้ว"

## 2. รัน
- รันสคริปต์ eval ของโปรเจกต์ (อยู่ใน repo โค้ด หรือ `scripts/` ของ vault) บันทึก `command`, `code_ref` (commit), `run_at`
- ถ้ารันผิดวิธีหรือสคริปต์ล้ม ให้ตั้ง `status: invalid` พร้อมเหตุผล ห้ามลบไฟล์

## 3. บันทึกผล
- คัดตัวเลขจากผลของสคริปต์ลง `result` ตามที่พิมพ์ ตั้ง `passed` ตามเกณฑ์ใน `metric` และ `status: done`
- หัวข้อ "ตัวอย่างที่ผิด": 3–5 ตัวอย่างที่ระบบตอบผิด ลบข้อมูลระบุตัวตนก่อน ห้ามใส่ข้อมูลลูกค้าจริง
- ใส่ `summary` หนึ่งบรรทัด (วัดอะไร ได้เท่าไร ผ่านหรือไม่) และ `model`

## 4. ลิงก์และปิดงาน
- เพิ่มลิงก์ eval ในหน้า `projects/<project>.md` ใต้ "งานของโปรเจกต์นี้"
- ถ้าผลนำไปสู่การเลือกทางใดทางหนึ่ง เสนอผู้ใช้ให้เขียน `decisions/D-xxx.md` จาก `packs/ai-engineering/templates/Decision.md`
- เพิ่มบรรทัดใน `log.md`: `- YYYY-MM-DD · eval · [[EV-xxx]] · project: <ชื่อ> · model: <ชื่อโมเดล>`
- รัน `python scripts/build_index.py` และ `python scripts/wiki_lint.py` ต้องไม่มี error แล้ว commit: `eval: EV-xxx [model: <ชื่อโมเดล>]`
