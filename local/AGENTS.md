## Local: vault-quant

### Hypothesis template และ deviation
- hypothesis ใหม่ทุกไฟล์สร้างจาก `local/templates/Hypothesis.md` แทน `packs/quant/templates/Hypothesis.md`
  (ที่ skill หรือขั้นตอนของ pack ระบุ template ของ pack ให้ใช้ของ local แทน) · ต่างจากของ pack ตรงที่เพิ่มหัวข้อ `## Deviations จาก pre-registration`
- ถ้าข้อมูลหรือการรันจริงต่างจาก Pre-registration (เช่น ข้อมูลขาดคอลัมน์ที่ระบุไว้) ห้ามแก้ส่วน Pre-registration หรือ frontmatter
  ให้บันทึกเป็นข้อ `D-n` ในหัวข้อ Deviations **ก่อน** รัน trial ที่ได้รับผล ตามรูปแบบใน template พร้อมจำนวน trial ทั้ง vault ตอนบันทึก
- deviation ใช้ได้เฉพาะกับรายละเอียดการปฏิบัติ ถ้าต้องเปลี่ยน signal, ช่วงเวลา, kill criteria หรืองบ trial ให้ตั้ง hypothesis ใหม่ (`status: idea`)
- ตัวอย่างที่ใช้งานจริง: [[H-001]] D-1 (ข้อมูลไม่มี delisting return)
