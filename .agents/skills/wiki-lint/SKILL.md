---
name: wiki-lint
description: ตรวจ vault ด้วย scripts/wiki_lint.py (frontmatter ตาม schema, wikilink เสีย, กติกาของ pack, โน้ตกำพร้า, ข้อมูลเก่า) แล้วแก้เฉพาะปัญหาโครงสร้าง ใช้เมื่อผู้ใช้สั่ง /wiki-lint หรือ hook หรือ pre-commit แจ้งว่า lint ไม่ผ่าน
---
<!-- สร้างด้วย scripts/sync_skills.py จาก core/skills/wiki-lint/SKILL.md ห้ามแก้ไฟล์นี้ตรงๆ ให้แก้ต้นฉบับแล้วรันสคริปต์ใหม่ -->

# /wiki-lint

1. รัน `python scripts/wiki_lint.py` (ผลเหมือนเดิมทุกครั้ง ห้ามตรวจด้วยการอ่านเองแทน)
   schema มาจาก `core/schema.yaml` + `packs/<pack>/schema.yaml` ของ pack ใน `wiki.yaml` + `local/schema.yaml`
2. **ERROR** ต้องแก้ให้หมด จัดกลุ่มตามไฟล์ แล้วแก้เฉพาะสิ่งที่ไม่ใช่เนื้อหา เช่น field ที่ขาด, enum สะกดผิด,
   wikilink ที่ชื่อไฟล์เปลี่ยน, frontmatter ที่ซ้อน object, `project` ที่ไม่มีหน้าใน `projects/`
3. **WARN** ให้รายงานผู้ใช้และเสนอวิธีแก้ แต่ต้องอ่านเนื้อหาก่อนแก้:
   - `ควรมี 'summary'`: อ่านโน้ตแล้วเขียนหนึ่งบรรทัดจากเนื้อหาที่มีอยู่
   - `orphan`: หาโน้ตที่ควรลิงก์มาหา (หน้า concept หรือหน้ารวม) แล้วเพิ่มลิงก์พร้อมเหตุผล ห้ามลิงก์เพื่อให้คำเตือนหายเฉยๆ
   - `as_of เก่า`: บอกผู้ใช้ว่าต้อง ingest เอกสารใหม่เรื่องอะไร ห้ามเลื่อนวันที่เองโดยไม่มีเอกสารใหม่
4. **ห้ามแก้เพื่อให้ lint ผ่าน** ในกรณีที่กติกาของ pack ห้ามไว้ (ดู `AGENTS.packs.md`) ให้รายงานผู้ใช้แทน เช่นใน pack quant:
   ตัวเลข metric, `trial_no`, `code_ref` ของ experiment · `kill_criteria` หรือส่วน Pre-registration ของ hypothesis ·
   การลบ experiment หรือ hypothesis
5. รัน `python scripts/build_index.py` แล้วรัน lint ซ้ำจนไม่มี error สรุปว่าแก้อะไรไปบ้าง และ warning ที่เหลือคืออะไร
