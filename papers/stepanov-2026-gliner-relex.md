---
type: paper
citekey: stepanov-2026-gliner-relex
title: "GLiNER-Relex: A Unified Framework for Joint Named Entity Recognition and Relation Extraction"
authors: ["Ihor Stepanov", "Oleksandr Lukashov", "Mykhailo Shtopko", "Vivek Kalyanarangan"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2605.10108"
url: "https://arxiv.org/abs/2605.10108"
working_paper: "arXiv:2605.10108v1 (11 May 2026) · ผู้เขียนหลักสังกัด Knowledgator ซึ่งเผยแพร่โมเดลนี้"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "โมเดล encoder ขนาดเล็ก (DeBERTa-v3-large) ดึง entity และความสัมพันธ์พร้อมกันแบบ zero-shot ตาม label ที่ผู้ใช้กำหนด · Micro-F1 เฉลี่ย 25.6% บน 4 benchmark สูงกว่า GPT-5-mini (22.1%) และเร็วกว่าราว 70 เท่า · ยังผิดมาก ไม่ได้ทดสอบกับข้อความการเงิน ข้อมูลฝึกติดป้ายด้วย LLM และตัวเลขของคู่เทียบในเนื้อความไม่ตรงกับตาราง"
model: "claude-opus-5-5"
tags: [paper, relation-extraction, knowledge-graph]
created: 2026-12-01
---

# GLiNER-Relex: A Unified Framework for Joint Named Entity Recognition and Relation Extraction

> อ่านจาก arXiv v1 (11 May 2026) `raw/pdf/stepanov-2026-gliner-relex-wp.pdf` 19 หน้า sha256 `f00b1750e4c2…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ยังไม่ตีพิมพ์ ตัวเลขอาจเปลี่ยน · เลขหน้าที่พิมพ์ท้ายหน้า = pdf page · อ่านครบทุกหน้า
> · ผู้เขียนเป็นทีมที่พัฒนาและเผยแพร่โมเดล (Knowledgator) ผลทั้งหมดเป็นการประเมินของผู้พัฒนาเอง

## สรุป 3 บรรทัด
- ขยาย GLiNER ให้ดึงทั้ง entity และความสัมพันธ์ (triplet) ในโมเดลเดียว ผู้ใช้กำหนดชนิด entity และชนิดความสัมพันธ์เป็นข้อความตอนใช้งานได้เลย ไม่ต้องฝึกใหม่ (p. 1, 4–8)
- บน 4 benchmark แบบ zero-shot ได้ Micro-F1 เฉลี่ย 25.6% เทียบ GPT-5-mini 22.1% ชนะชัดใน DocRED (31.3 vs 18.6) และ CrossRE (18.1 vs 12.4) แต่แพ้ใน CoNLL04 และ FewRel (p. 12–13 Table 2)
- เร็วกว่า GPT-5-mini ราว 70 เท่า (0.9 วินาทีต่อเอกสาร vs 64 วินาที) แต่ผู้เขียนยอมรับว่าความแม่นยำลดลงในข้อความที่มี entity หนาแน่น เช่น รายงานการเงิน (p. 13, 15)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | สถาปัตยกรรม: ต่อ label ชนิด entity (นำด้วย [ENT]) label ชนิดความสัมพันธ์ (นำด้วย [REL]) และข้อความเข้า encoder เดียวกัน · หา span ของ entity ด้วย dot product กับ embedding ของชนิด entity · สร้างคู่ entity แล้วให้คะแนนกับ embedding ของชนิดความสัมพันธ์ | fact | p. 4–8 Figure 1 |
| 2 | โมเดลที่เผยแพร่ใช้ DeBERTa-v3-large + BiLSTM รับข้อความได้ไม่เกิน 2048 คำ span ยาวไม่เกิน 12 คำ · สร้างคู่ entity แบบทุกคู่ (|E| × (|E| − 1)) · ส่วนกรองคู่ด้วย adjacency มีในโค้ดแต่ไม่ได้เปิดในโมเดลที่เผยแพร่ | fact | p. 7, 9–10 Table 1 |
| 3 | ค่าเกณฑ์ตอนใช้งาน: entity 0.3 ความสัมพันธ์ 0.5 (ค่าตั้งต้นของ API) · โมเดลชื่อ `knowledgator/gliner-relex-large-v1.0` | fact | p. 10 Table 1, p. 13–14 |
| 4 | ข้อมูลฝึก: ขั้นแรกข้อความจาก FineWeb ราว 1 ล้านประโยค + 50,000 เอกสาร ติดป้ายด้วย Qwen3-32B · ขั้นที่สองราว 3,000 ตัวอย่างติดป้ายด้วย Gemini สองรอบ (ดึงแล้วแก้) · paper ไม่ระบุช่วงวันที่ของข้อความที่ใช้ฝึก | fact / open question | p. 9 |
| 5 | การประเมิน: zero-shot บน CoNLL04, DocRED, FewRel, CrossRE วัดด้วย Micro-F1 ของความสัมพันธ์ · GLiREL ได้ entity ที่ถูกต้องเป็น input (เปรียบเทียบตรงไม่ได้) · GPT-5-mini ใช้ prompt ครั้งเดียว · ไม่มี significance test หรือค่าความแปรปรวน | fact | p. 10–11 |
| 6 | Table 2 (Micro-F1 %, CoNLL04 / DocRED / FewRel / CrossRE / เฉลี่ย): GLiNER-Relex 40.4 / 31.3 / 12.5 / 18.1 / 25.6 · GPT-5-mini 42.4 / 18.6 / 15.0 / 12.4 / 22.1 · GLiNER2 32.9 / 11.7 / 20.8 / 6.0 / 17.8 · GLiREL (entity ถูกต้อง) 4.5 / 2.4 / 24.0 / 1.4 / 8.1 | fact | p. 12 Table 2 |
| 7 | ตัวเลขของ GLiNER2 ในเนื้อความไม่ตรงกับ Table 2 ทุกชุด (34.1, 12.4, 16.8, 4.9 เฉลี่ย 17.1 vs ในตาราง 32.9, 11.7, 20.8, 6.0 เฉลี่ย 17.8) และ GLiREL ใน DocRED/FewRel (2.2, 23.9 vs 2.4, 24.0) · ค่าเฉลี่ยในตารางตรงกับตัวเลขในตาราง ค่า 17.1 ในเนื้อความตรงกับตัวเลขในเนื้อความ | open question | p. 12–13 Table 2 · คำนวณด้วยสคริปต์ด้านล่าง |
| 8 | ใน FewRel ซึ่งมี 100 ชนิดความสัมพันธ์ GLiNER-Relex ได้เพียง 12.5% ต่ำกว่าทุกระบบ end-to-end · ผู้เขียนอธิบายว่าชนิดความสัมพันธ์ละเอียดมากเป็นเรื่องยากสำหรับ embedding ของชนิด | fact / interpretation (ของผู้เขียน) | p. 12, 14 |
| 9 | ความเร็ว: 50 เอกสารจาก FineWeb (เฉลี่ย 288 คำ) schema 6 ชนิด entity 50 ชนิดความสัมพันธ์ · GLiNER-Relex บน GPU L4 0.9 วินาทีต่อเอกสาร · GPT-5-mini ผ่าน API 64 วินาที (รวม latency เครือข่าย) · ต่างกันราว 70 เท่า | fact | p. 13 |
| 10 | ข้อจำกัดที่ผู้เขียนยอมรับ: zero-shot ยังสู้โมเดล supervised หรือ LLM ชั้นนำไม่ได้ทุก benchmark · ความแม่นยำลดในข้อความที่มี entity หนาแน่นเพราะคู่เพิ่มแบบกำลังสอง ระบุชื่อรายงานการเงินเป็นตัวอย่าง · เอกสารยาวทำได้จำกัดและตัดท้ายเกิน 2048 คำ | interpretation (ของผู้เขียน) / fact | p. 11, 14–15 |
| 11 | ผู้เขียนเสนอให้ใช้เป็นตัวดึงข้อมูลของ GraphRAG แทน LLM แต่ยังไม่ได้เทียบคุณภาพของ GraphRAG ที่ใช้โมเดลนี้กับที่ใช้ LLM | interpretation (ของผู้เขียน) | p. 14 |
| 12 | Micro-F1 เฉลี่ย 25.6% แปลว่าความสัมพันธ์ที่ดึงได้ส่วนใหญ่ยังผิดหรือขาด ถ้าใช้สร้างเส้นหุ้น–หุ้นใน H-004 ต้องวัดอัตราผิดบนเอกสารการเงินเองก่อน (ตาม checklist สุ่มตรวจของ H-004) | interpretation (ของเรา) | p. 12 Table 2 |
| 13 | ข้อมูลฝึกมาจากข้อความเว็บที่ติดป้ายด้วย LLM ซึ่ง paper ไม่ระบุวันที่ ถ้าใช้กับ backtest ต้องถือว่าโมเดลอาจเห็นข้อความหลังช่วง in-sample แล้ว · ความเสี่ยงนี้น่าจะต่ำกว่าการให้ LLM ใหญ่ดึงหรือให้คะแนนโดยตรง แต่ paper ไม่มีหลักฐานเรื่องนี้ | interpretation (ของเรา) | p. 9 |
| 14 | ชนิดความสัมพันธ์กำหนดด้วยข้อความได้ (เช่น "located in", "designed by") H-004 จึงกำหนดชนิดเส้นหุ้น–หุ้นได้ล่วงหน้าใน pre-registration · ชุด label และค่าเกณฑ์ทั้งสองเป็น hyperparameter ที่ต้องกำหนดบน in-sample | interpretation (ของเรา) | p. 13–14 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

claim 7 และ 9 คำนวณด้วยสคริปต์ Python: ค่าเฉลี่ยของตัวเลขใน Table 2 = GLiREL 8.08, GLiNER2 17.85, GPT-5-mini 22.1, GLiNER-Relex 25.58 · ค่าเฉลี่ยของตัวเลข GLiNER2 ในเนื้อความ = 17.05 · ส่วนต่าง DocRED กับ GLiNER2 = 19.6 (ตาราง) หรือ 18.9 (เนื้อความ) · ความเร็ว 1.11 / 0.016 = 69.4 เท่า

## วิธีการ (data, universe, period, signal)
- **benchmark:** CoNLL04 (ข่าว), DocRED (Wikipedia ระดับเอกสาร 96 ชนิดความสัมพันธ์), FewRel (100 ชนิดจาก Wikidata), CrossRE (หลายโดเมน รวมข่าวและการเมือง) (p. 10–11)
- **คู่เทียบ:** GLiREL (ได้ entity ที่ถูกต้อง), GLiNER2, GPT-5-mini แบบ prompt (p. 11)
- **ตัววัด:** Micro-F1 ของความสัมพันธ์ แบบ zero-shot ไม่มีตัวอย่างจากชุดทดสอบ (p. 11)
- **ข้อมูลฝึก:** FineWeb ติดป้ายด้วย Qwen3-32B และ Gemini (p. 9)
- ไม่มีข้อมูลการเงิน ไม่มีราคา ไม่มี signal เทรด

## ใช้กับงานเราอย่างไร
- เป็นตัวเลือกโมเดลเล็กสำหรับดึงเส้นหุ้น–หุ้นจากข่าวและเอกสารใน [[H-004]] โปรเจกต์ [[statarb-research]] ตรงกับขอบเขตที่ห้ามใช้ LLM ใหญ่ ดูหน้า [[retrieval-augmented-generation]]
- ต่างจาก GLiNER + FinBERT ที่ [[bastakoti-2026-graph-rag-sentiment]] ใช้ ซึ่งดึงเฉพาะ entity แล้วไม่อธิบายว่าสร้างเส้นอย่างไร (p. 3 ของ Bastakoti) โมเดลนี้ให้ชนิดความสัมพันธ์มาพร้อมกัน (interpretation ของเรา)
- ความแม่นยำยังต่ำ (claim 12) และยังไม่มีหลักฐานบนข้อความการเงิน จึงยิ่งยืนยันว่า H-004 ต้องสุ่มตรวจเส้นด้วยคนก่อน pre-register และอาจต้องตรวจเฉพาะเรื่องเวลาตามที่ [[kumar-2026-finreflectkg]] พบ (p. 10 ของ Kumar)
- ต่างจากงานเรา: วัดความถูกต้องของการดึงบนข้อความทั่วไป ไม่ได้สร้าง graph ไม่ได้วัดคุณภาพของ graph ต่องานปลายทาง

## Open questions
- อัตราผิดของโมเดลนี้บน 10-K หรือข่าวการเงิน โดยเฉพาะความสัมพันธ์ระหว่างบริษัท (คู่แข่ง ลูกค้า ซัพพลายเออร์)
- ข้อมูลฝึก (FineWeb) ครอบคลุมช่วงเวลาไหน (claim 4, 13)
- ตัวเลขของ GLiNER2 และ GLiREL ชุดไหนถูก (claim 7)
- GraphRAG ที่ใช้โมเดลนี้ดึงข้อมูลได้คุณภาพเทียบกับที่ใช้ LLM อย่างไร (ผู้เขียนยังไม่ได้ทำ p. 14)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[stepanov-2026-gliner-relex-explained]]
- paper: [[bastakoti-2026-graph-rag-sentiment]] (ใช้ GLiNER ดึง entity) · [[kumar-2026-finreflectkg]] (ข้อผิดพลาดของ triplet บน 10-K) · [[edge-2024-graphrag]]
- hypothesis: [[H-004]]
