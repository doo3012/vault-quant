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
