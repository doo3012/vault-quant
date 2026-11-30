---
type: source
id: source-id                # kebab-case ภาษาอังกฤษ ตรงกับชื่อไฟล์
title: ""
doc_type: article            # ค่าที่ใช้ได้ดูใน core/schema.yaml และ schema ของ pack ที่เปิด
authors: []
published:                   # วันที่เอกสารเผยแพร่ YYYY-MM-DD
url: ""
sha256: ""                   # hash ของไฟล์ต้นฉบับใน raw/ (ถ้าเป็นไฟล์)
text_origin:                 # text-layer | ocr-engine | ocr-llm (ดู skill ocr-source)
ocr_by: ""                   # engine หรือโมเดลที่ใช้ OCR (บังคับเมื่อ text_origin เป็น ocr-*)
locator: page                # page | section | timestamp: ที่มาในตารางใช้หน่วยไหน
status: queued               # queued | ingested | reviewed
summary: ""                  # หนึ่งบรรทัด ใช้สร้าง index.md
project: ""                  # ใส่เมื่อเป็นของโปรเจกต์เดียว
model: ""                    # โมเดลที่เขียนโน้ตนี้
tags: [source]
created: {{date}}
---

# {{title}}

## สรุป 3 บรรทัด

## Claim table
| # | Claim | ประเภท | ที่มา (หน้า / หัวข้อ / นาที) |
|---|---|---|---|
| 1 |  | fact / interpretation (ผู้เขียน) / interpretation (เรา) / open question | p. |

## ขัดหรือเสริมกับเอกสารอื่น
- 

## Open questions

## เกี่ยวข้องกับ
- concept:
- บทความ:
