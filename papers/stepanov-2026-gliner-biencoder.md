---
type: paper
citekey: stepanov-2026-gliner-biencoder
title: "The Million-Label NER: Breaking Scale Barriers with GLiNER bi-encoder"
authors: ["Ihor Stepanov", "Mykhailo Shtopko", "Dmytro Vodianytskyi", "Oleksandr Lukashov"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2602.18487"
url: "https://arxiv.org/abs/2602.18487"
working_paper: "arXiv:2602.18487v1 (11 Feb 2026) · Knowledgator Engineering ผู้พัฒนาและเผยแพร่โมเดล"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "GLiNER แบบ bi-encoder แยก encoder ของข้อความกับของชื่อชนิด entity ทำให้คำนวณ embedding ของชนิดไว้ล่วงหน้าได้ · gliner-bi-large-v2.0 (รุ่นที่ Bastakoti ใช้) ได้ F1 เฉลี่ย 61.5% บน CrossNER/MIT และ 49.7% บน 19 ชุด · เร็วกว่า uni-encoder 130 เท่าที่ 1024 ชนิด · เสนอ GLiNKER สำหรับ entity linking แต่ไม่มีผลประเมิน · ไม่มีข้อมูลการเงิน"
model: "claude-opus-5-5"
tags: [paper, ner, knowledge-graph]
created: 2026-12-01
---

# The Million-Label NER: Breaking Scale Barriers with GLiNER bi-encoder

> อ่านจาก arXiv v1 (11 Feb 2026) `raw/pdf/stepanov-2026-gliner-biencoder-wp.pdf` 13 หน้า sha256 `67e811745ea4…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ยังไม่ตีพิมพ์ ตัวเลขอาจเปลี่ยน · เลขหน้าที่พิมพ์ท้ายหน้า = pdf page · อ่านครบทุกหน้า
> · ผู้เขียนเป็นทีมที่พัฒนาโมเดล เทียบเฉพาะกับโมเดล GLiNER รุ่นอื่น ไม่มี LLM เป็นคู่เทียบ

## สรุป 3 บรรทัด
- GLiNER ต้นฉบับใส่ชื่อชนิด entity กับข้อความเข้า encoder เดียวกัน ต้นทุนจึงโตแบบกำลังสองตามจำนวนชนิด · รุ่น bi-encoder แยก encoder ของชนิด (sentence transformer) กับของข้อความ และคำนวณ embedding ของชนิดเก็บไว้ล่วงหน้าได้ (p. 1–3)
- gliner-bi-large-v2.0 (530M) ได้ Micro-F1 เฉลี่ย 61.5% บน 7 ชุด CrossNER/MIT และ 49.7% บน 19 ชุด เทียบ gliner_large-v2.5 แบบเดิม 60.9% และ 46.4% (p. 7–9 Table 1–3)
- เมื่อคำนวณ embedding ของชนิดไว้ก่อน ความเร็วแทบไม่ลดเมื่อเพิ่มชนิดถึง 1024 (−5.2%) ขณะที่แบบเดิมลด 98.7% ต่างกัน 130 เท่า (p. 9–10 Table 4)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | GLiNER แบบเดิม (uni-encoder) ประมวลชนิด entity m ชนิดกับข้อความ n token ใน self-attention เดียว ต้นทุน O((n + m)²) · bi-encoder แยกสอง encoder ต้นทุนของข้อความเป็น O(n²) ไม่ขึ้นกับจำนวนชนิดเมื่อคำนวณ embedding ของชนิดไว้ก่อน · มี cross-attention fusion เป็นตัวเลือก | fact | p. 2–4 Figure 1 |
| 2 | รุ่นที่เผยแพร่ (ModernBERT/Ettin เป็น encoder ข้อความ): edge 60M (MiniLM-L6), small 108M (MiniLM-L12), base 194M (bge-small-en-v1.5), large 530M (ettin-encoder-400m + bge-base-en-v1.5) | fact | p. 6–7 Table 1 |
| 3 | ข้อมูลฝึก: ขั้นแรก 8M ตัวอย่างจาก FineFineWeb (edge 10M) ติดป้ายด้วย GPT-4o · ขั้นหลัง 40k ตัวอย่างคุณภาพสูง ยาวถึง 2048 token (ไม่ระบุแหล่งและวิธีติดป้าย) · paper ไม่ระบุช่วงวันที่ของข้อความ | fact / open question | p. 5 |
| 4 | การประเมิน: zero-shot ค่าเกณฑ์ 0.4 วัดระดับ span · ความเร็ววัดบน H100 batch size 1 เฉลี่ย 10 รอบต่อค่า · เทียบเฉพาะ GLiNER รุ่น v2.5 แบบเดิม | fact | p. 7 |
| 5 | Table 1 (เฉลี่ย 7 ชุด CrossNER + MIT): edge 54.0% · small 57.2% · base 60.3% · large 61.5% · base ได้ 98% ของ large และเร็วกว่า 2.6 เท่าเมื่อคำนวณ embedding ของชนิดไว้ก่อน | fact | p. 7 Table 1 · คำนวณด้วยสคริปต์ด้านล่าง |
| 6 | Table 2 (19 ชุด): เฉลี่ย edge 47.0% small 48.8% base 49.7% large 49.7% · ชุดที่ยากยังต่ำทุกขนาด HarveyNER 10.6–15.0% FabNER 22.4–24.3% · ACE 2004/2005 ราว 26–32% | fact | p. 8 Table 2 |
| 7 | เทียบ uni-encoder v2.5 (Table 3): large 60.9% บน 7 ชุด และ 46.4% บน 19 ชุด · bi-encoder ดีกว่าชัดใน GENIA (60.1 vs 46.9) MultiNERD (68.0 vs 50.9) OntoNotes (33.3 vs 22.8) | fact | p. 8–10 Table 2–3 |
| 8 | ข้อความใน paper ขัดกับตารางของตัวเอง: (ก) บอกว่า uni-encoder ดีกว่าใน CoNLL 2003 "65.4% vs 66.5%" แต่ 66.5% คือ bi-large และ uni-large ได้ 64.2% (ข) บอกว่า GENIA ขึ้นจาก 50.1% เป็น 60.1% "ระหว่าง edge กับ base" แต่ 60.1% คือ large (base ได้ 56.8%) ซึ่งหน้า 10 เขียนถูก | open question | p. 8–10 Table 2–3 |
| 9 | ความเร็ว (Table 4): ที่ 1024 ชนิด edge แบบคำนวณล่วงหน้า 18.3 ตัวอย่าง/วินาที เทียบ gliner_small-v2.5 0.14 (130 เท่า) · ไม่คำนวณล่วงหน้ายังเร็วกว่า 23 เท่า · large 2.64 vs 0.03 (88 เท่า) · ค่าที่ 4 ชนิดของรุ่นที่ไม่คำนวณล่วงหน้าตกลงผิดปกติ (edge 5.05) ซึ่งไม่มีคำอธิบาย | fact | p. 9–10 Table 4 |
| 10 | ตัวเลข "100 ชนิด 5.3 เท่า (1.96M vs 368K ครั้งต่อวัน)" ไม่มีคอลัมน์ 100 ชนิดในตาราง · คำนวณกลับได้ 22.69 และ 4.26 ตัวอย่าง/วินาที ซึ่งตรงกับคอลัมน์ 128 ชนิดของ edge แบบคำนวณล่วงหน้ากับ gliner_small-v2.5 | interpretation (ของเรา) | p. 10–11 Table 4 · คำนวณด้วยสคริปต์ด้านล่าง |
| 11 | ผู้เขียนเสนอ GLiNKER เป็น pipeline สำหรับ entity linking (ดึง mention → หา candidate จาก knowledge base เช่น Wikidata → เลือก entity) โดยใช้ embedding ของ entity ที่คำนวณไว้ก่อน · paper ไม่มีตัวเลขประเมิน GLiNKER | fact / interpretation (ของผู้เขียน) | p. 1–2, 11 |
| 12 | ข้อจำกัดที่ผู้เขียนระบุ: entity ที่ขึ้นกับบริบทมากยังทำได้ไม่ดี · span ยาวไม่เกิน 12 token อาจไม่พอสำหรับข้อความกฎหมายหรือวิทยาศาสตร์ · ยังไม่ได้ศึกษา cross-attention fusion อย่างเป็นระบบ | interpretation (ของผู้เขียน) | p. 11 |
| 13 | gliner-bi-large-v2.0 คือรุ่นที่ [[bastakoti-2026-graph-rag-sentiment]] ใช้ดึงชื่อหุ้นจากข่าว (p. 3 ของ Bastakoti) · F1 เฉลี่ย 49.7% บน 19 ชุดทั่วไปบอกว่า entity ที่ดึงได้ผิดหรือขาดไม่น้อย และ paper ไม่ได้ทดสอบชนิดอย่าง "Stock Ticker" ที่ Bastakoti ตั้งเอง | interpretation (ของเรา) | p. 7–8 Table 1–2 |
| 14 | ถ้า H-004 จะเชื่อมชื่อบริษัทกับ ticker แนว GLiNKER (เก็บ embedding ของบริษัททุกตัวไว้ล่วงหน้าแล้วจับคู่) ตรงกับโครงสร้างนี้ แต่ต้องวัดความแม่นยำเอง และรายชื่อบริษัทต้องเป็นแบบ point-in-time | interpretation (ของเรา) | p. 2, 11 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

claim 5, 9 และ 10 ตรวจด้วยสคริปต์ Python จากค่าใน Table 1 และ 4: 61.5/54.0 − 1 = 13.9% · 60.3/61.5 = 98.0% · 9.51/3.60 = 2.64 เท่า · 18.3/0.14 = 130.7 · 3.23/0.14 = 23.1 · 2.64/0.03 = 88.0 · 1 − 18.3/19.3 = 5.2% · 1 − 0.14/10.7 = 98.7% · 1.96M/86,400 = 22.69 และ 368K/86,400 = 4.26 ตัวอย่าง/วินาที

## วิธีการ (data, universe, period, signal)
- **ข้อมูลฝึก:** FineFineWeb 8–10M ตัวอย่างติดป้ายด้วย GPT-4o + 40k ตัวอย่างขั้นหลัง (p. 5)
- **ข้อมูลทดสอบ:** 26 ชุด (7 ชุด CrossNER/MIT + 19 ชุดหลายโดเมน: ชีวการแพทย์ ทวีต ข่าว เทคนิค) แบบ zero-shot (p. 7–8, 12)
- **ตัววัด:** Micro-F1 ระดับ span ค่าเกณฑ์ 0.4 · ความเร็วเป็นตัวอย่างต่อวินาทีบน H100 (p. 7)
- **คู่เทียบ:** GLiNER v2.5 แบบ uni-encoder สามขนาด (p. 8–9)
- ไม่มีข้อมูลการเงิน ไม่มีราคา ไม่มี signal เทรด

## ใช้กับงานเราอย่างไร
- ยืนยันว่ารุ่นที่ [[bastakoti-2026-graph-rag-sentiment]] ใช้คือ gliner-bi-large-v2.0 จาก paper นี้ และเป็นตัวเลือกดึง entity ใน [[H-004]] โปรเจกต์ [[statarb-research]] ดูหน้า [[retrieval-augmented-generation]]
- **ความแม่นยำ** อยู่ระดับเดียวกับ GLiNER ต้นฉบับ ([[zaratiana-2024-gliner]] p. 5367–5368) ไม่ได้ดีขึ้นมาก ส่วนที่ได้คือความเร็วเมื่อมีชนิดจำนวนมาก (interpretation ของเรา)
- **entity linking:** แนว GLiNKER ตรงกับช่องว่างที่ H-004 ต้องปิด (เชื่อมชื่อบริษัทกับ ticker) แต่ paper ไม่มีผลประเมิน (claim 11, 14)
- **ข้อมูลฝึกติดป้ายด้วย GPT-4o** และไม่ระบุช่วงวันที่ (claim 3) ต้องบันทึกเป็นความเสี่ยงตาม checklist ของ H-004
- ต่างจากงานเรา: วัดบน benchmark ทั่วไป ไม่ได้ดึงความสัมพันธ์ และไม่มีข้อความการเงิน

## Open questions
- GLiNKER แม่นแค่ไหนเมื่อเชื่อมชื่อบริษัทกับรายชื่อบริษัทจดทะเบียน (paper ไม่มีตัวเลข)
- ช่วงวันที่ของ FineFineWeb และข้อมูลขั้นหลัง 40k ตัวอย่างมาจากไหน (claim 3)
- ข้อความที่ขัดกับตาราง (claim 8) และค่าความเร็วที่ตกที่ 4 ชนิด (claim 9) จะแก้ในฉบับหลังหรือไม่

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[stepanov-2026-gliner-biencoder-explained]]
- paper: [[zaratiana-2024-gliner]] (GLiNER ต้นฉบับ) · [[stepanov-2026-gliner-relex]] (ทีมเดียวกัน ดึงความสัมพันธ์) · [[bastakoti-2026-graph-rag-sentiment]] (ใช้ gliner-bi-large-v2.0)
- hypothesis: [[H-004]]
