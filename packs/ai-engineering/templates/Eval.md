---
type: eval
id: EV-000
project: ""              # ชื่อไฟล์ใน projects/
question: ""             # อยากรู้อะไร เช่น "prompt v2 ตอบถูกมากกว่า v1 ในคำถามเรื่องการคืนเงินหรือไม่"
dataset: ""              # ชุดข้อมูลและเวอร์ชัน เช่น "refund-qa v3 (120 ข้อ, ชุด holdout)"
metric: ""               # วัดอย่างไรและเกณฑ์ผ่าน เช่น "exact-match accuracy >= 0.85"
run_no: 1                # ลำดับการรันของ question เดียวกัน
status: planned          # planned | running | done | invalid
system_under_test: ""    # โมเดล + เวอร์ชัน + prompt/commit ที่ถูกวัด
code_ref: ""             # commit ของโค้ดที่ใช้รัน
command: ""              # คำสั่งที่รัน
result:                  # ตัวเลขจากสคริปต์เท่านั้น
passed:                  # true | false ตามเกณฑ์ใน metric
run_at:
summary: ""
model: ""                # โมเดลที่เขียนโน้ตนี้ (ไม่ใช่โมเดลที่ถูกวัด)
tags: [eval]
---

# EV-000

> `question`, `dataset`, `metric` เขียนก่อนรัน ห้ามแก้หลังเห็นผล · ตัวเลขในไฟล์นี้ต้องมาจากสคริปต์

## สิ่งที่ถูกวัด

## ผลลัพธ์

## ตัวอย่างที่ผิด (ลบข้อมูลระบุตัวตนแล้ว)

## ข้อจำกัดที่รู้อยู่แล้ว

## ทำอะไรต่อ
