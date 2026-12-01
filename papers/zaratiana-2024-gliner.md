---
type: paper
citekey: zaratiana-2024-gliner
title: "GLiNER: Generalist Model for Named Entity Recognition using Bidirectional Transformer"
authors: ["Urchade Zaratiana", "Nadi Tomeh", "Pierre Holat", "Thierry Charnois"]
year: 2024
journal: "Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)"
pages: "5364–5376"
doi: "10.18653/v1/2024.naacl-long.300"
url: "https://aclanthology.org/2024.naacl-long.300.pdf"
working_paper: "arXiv:2311.08526 (ไม่ได้ใช้ อ่านจากฉบับตีพิมพ์)"
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "NER แบบ zero-shot ด้วย encoder ขนาดเล็ก (50M–0.3B) จับคู่ span ในข้อความกับชื่อชนิด entity ที่ผู้ใช้กำหนด · GLiNER-L ได้ F1 เฉลี่ย 60.9 บน OOD benchmark เทียบ ChatGPT 47.5 และ 47.8 บน 20 ชุดเทียบ 36.5 · ฝึกด้วย Pile-NER ที่ ChatGPT ติดป้าย · ไม่มีชุดข้อมูลการเงินและไม่เชื่อม entity กับ ticker"
model: "claude-opus-5-5"
tags: [paper, ner, knowledge-graph]
created: 2026-12-01
---

# GLiNER: Generalist Model for Named Entity Recognition using Bidirectional Transformer

> อ่านจากฉบับตีพิมพ์ใน NAACL 2024 (ACL Anthology) `raw/pdf/zaratiana-2024-gliner.pdf` 13 หน้า sha256 `835184a0203f…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: fulltext** เลขหน้าเป็นของ proceedings (pp. 5364–5376) · อ่านเนื้อหาหลักครบ (p. 5364–5372) และ Limitations (p. 5372) · ส่วนที่เหลือเป็นรายการอ้างอิง
> · ตัวเลขของคู่เทียบใน Table 1–2 ผู้เขียนคัดมาจาก paper อื่น ไม่ได้รันใหม่ (p. 5367–5368)

## สรุป 3 บรรทัด
- GLiNER มองการหา entity เป็นการจับคู่ระหว่าง embedding ของช่วงคำ (span) กับ embedding ของชื่อชนิด entity ใน encoder ตัวเดียว ผู้ใช้จึงกำหนดชนิด entity เป็นข้อความได้ตอนใช้งาน (p. 5365–5366)
- โมเดลใหญ่สุด (0.3B) ได้ F1 เฉลี่ย 60.9 บน OOD benchmark 7 ชุด เทียบ ChatGPT 47.5 และ UniNER-13B 55.6 และ 47.8 บน 20 ชุด เทียบ ChatGPT 36.5 แบบ zero-shot (p. 5367–5368 Table 1–2)
- ฝึกด้วย Pile-NER ซึ่งเป็นข้อความ 44,889 ตอนจาก Pile ที่ ChatGPT ติดป้าย มี 13k ชนิด entity (p. 5367) · ไม่มีชุดข้อมูลการเงินในการทดสอบ

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | input คือชื่อชนิด entity ที่นำด้วย [ENT] ต่อด้วย [SEP] และข้อความ · encoder (DeBERTa-v3) ประมวลทั้งหมดพร้อมกัน · embedding ของชนิดผ่าน FFN สองชั้น · embedding ของ span = FFN ของการต่อ embedding คำแรกกับคำสุดท้าย · span ยาวไม่เกิน 12 คำ | fact | p. 5365–5366 Figure 2 |
| 2 | คะแนนการจับคู่ = sigmoid ของ dot product ระหว่าง span กับชนิด ฝึกด้วย binary cross-entropy · ตอนใช้งานเลือก span ที่คะแนนเกิน 0.5 แบบ greedy ไม่ให้ซ้อนกัน (flat) หรือซ้อนได้เฉพาะแบบอยู่ข้างในทั้งหมด (nested) | fact | p. 5366 |
| 3 | ข้อมูลฝึก Pile-NER (Zhou et al. 2023): สุ่ม 50,000 ข้อความจาก Pile ให้ ChatGPT ดึง entity และชนิดเองโดยไม่กำหนดชนิด หลังกรองเหลือ 44,889 ตอน 240k span 13k ชนิด · ระหว่างฝึกสุ่มชนิดที่ไม่มีในข้อความเป็นตัวอย่างลบ และจำกัด 25 ชนิดต่อประโยค | fact | p. 5367 Figure 3 |
| 4 | ขนาดโมเดล: S 50M, M 90M, L 0.3B · GLiNER-L ฝึก 5 ชั่วโมงบน A100 80GB | fact | p. 5367 Table 1 |
| 5 | OOD benchmark (7 ชุดจาก CrossNER และ MIT) F1 เฉลี่ย: GLiNER-L 60.9 · GoLLIE (7B) 58.0 · UniNER-13B 55.6 · GLiNER-M 55.4 · GLiNER-S 52.7 · ChatGPT 47.5 · InstructUIE (11B) 47.2 | fact | p. 5367 Table 1 |
| 6 | 20 ชุดข้อมูล NER (ชีวการแพทย์ ข่าว ทวีต ฯลฯ) F1 เฉลี่ย: GLiNER-L 47.8 · UniNER-7B 45.7 · ChatGPT 36.5 · GLiNER-L ดีที่สุด 13 จาก 20 ชุด แต่แย่กว่า UniNER ในชุดทวีต | fact | p. 5368 Table 2 |
| 7 | ตัวเลขของ ChatGPT, Vicuna, UniNER, USM, InstructUIE และ GoLLIE คัดมาจาก paper ต้นทาง ไม่ได้รันใหม่ในเงื่อนไขเดียวกัน · ไม่มี significance test | fact / interpretation (ของเรา) | p. 5367–5368 Table 1–2 |
| 8 | ผู้เขียนตีความว่าโมเดลเล็กของตน (90M) ได้ผลใกล้ UniNER-13B ทั้งที่เล็กกว่า 140 เท่า และ GLiNER-L ดีกว่า UniNER เฉลี่ย 5 จุด | interpretation (ของผู้เขียน) | p. 5368 |
| 9 | ภาษาอื่น (MultiCoNER): GLiNER-Multi เฉลี่ย 32.9 ChatGPT 29.9 GLiNER-En 23.6 โมเดล supervised 54.9 · GLiNER-En ได้ Bengali เพียง 0.89 | fact | p. 5369 Table 3 |
| 10 | เมื่อ fine-tune บน 20 ชุด GLiNER-L ที่ผ่าน Pile-NER ได้ 82.9 ไม่ผ่าน 82.1 InstructUIE 81.2 UniNER 84.8 · ประโยชน์ของการฝึกก่อนมากที่สุดเมื่อข้อมูลน้อย (ต่าง 5.6 จุดที่ 100 ตัวอย่างต่อชุด) | fact | p. 5369–5370 Table 4, Figure 5 |
| 11 | ablation: ตัวอย่างลบ 50% ได้ F1 60.9 · ไม่มีตัวอย่างลบ 53.3 (precision ต่ำ) · 75% ได้ 58.6 (recall ต่ำ) · DeBERTa-v3 ดีกว่า BERT, RoBERTa, ALBERT, ELECTRA · XLNet ได้ไม่เกิน 3 F1 | fact | p. 5370–5371 Table 5, Figure 4, 6 |
| 12 | ข้อจำกัดที่ผู้เขียนระบุ: ดึง entity ที่ไม่ต่อเนื่องไม่ได้ · วัดด้วย exact match อาจมองข้าม partial match | interpretation (ของผู้เขียน) | p. 5372 |
| 13 | GLiNER คืน span ของข้อความกับชนิด ไม่ได้เชื่อม entity กับ ID เช่น ticker (entity linking) · ถ้าใช้ใน H-004 ต้องมีขั้นแปลงชื่อบริษัทเป็น ticker แยกต่างหาก ซึ่งเป็นแหล่งผิดพลาดเพิ่ม | interpretation (ของเรา) | p. 5365–5366 |
| 14 | ข้อความฝึกมาจาก Pile (Gao et al. 2020 ตามรายการอ้างอิง) แต่ป้ายมาจาก ChatGPT และ paper ไม่ระบุช่วงวันที่ของข้อความ · ถ้าใช้ใน backtest ต้องตรวจช่วงข้อมูลฝึกของรุ่นที่ใช้จริง (เช่น gliner-bi-large-v2.0 ที่ Bastakoti ใช้เป็นคนละรุ่น) | interpretation (ของเรา) / open question | p. 5367, 5373 |

เลขหน้า: เลข proceedings = pdf page + 5363 (pdf page 1 = p. 5364)

ส่วนต่างที่อ้างใน claim 5–6 คำนวณด้วยสคริปต์: 60.9 − 55.6 = 5.3 (GLiNER-L vs UniNER-13B) · 60.9 − 53.7 = 7.2 (vs UniNER-7B) · 47.8 − 45.7 = 2.1 · 47.8 − 36.5 = 11.3

## วิธีการ (data, universe, period, signal)
- **ข้อมูลฝึก:** Pile-NER 44,889 ตอน 13k ชนิด entity ที่ ChatGPT ติดป้าย (p. 5367)
- **ข้อมูลทดสอบ:** OOD benchmark 7 ชุด (CrossNER: AI, literature, music, politics, science · MIT: movie, restaurant) · 20 ชุด NER หลายโดเมน · MultiCoNER 11 ภาษา (p. 5368)
- **ตัววัด:** F1 แบบ exact match ทั้งขอบเขตของ span และชนิด (p. 5368)
- **การตั้งค่า:** DeBERTa-v3 · AdamW · 30k step · dropout 0.4 (p. 5367)
- ไม่มีข้อมูลการเงิน ไม่มีราคา ไม่มี signal เทรด

## ใช้กับงานเราอย่างไร
- เป็นต้นฉบับของตระกูลโมเดลที่ [[bastakoti-2026-graph-rag-sentiment]] ใช้ดึง entity (รุ่น bi-encoder) และที่ [[stepanov-2026-gliner-relex]] ขยายเป็นการดึงความสัมพันธ์ เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]]
- **ความแม่นยำ:** F1 แบบ zero-shot อยู่ราว 48–61 บน benchmark ทั่วไป (claim 5–6) แปลว่า entity ที่ดึงได้ยังผิดหรือขาดมาก ก่อนจะต่อด้วยขั้นดึงความสัมพันธ์ (interpretation ของเรา)
- **ขาดขั้นเชื่อม entity กับ ticker** (claim 13) ซึ่ง H-004 ต้องมีถ้าจะสร้างเส้นหุ้น–หุ้น
- **fine-tune ช่วยมาก:** ถ้ามีข้อมูลติดป้ายเพียง 100 ตัวอย่างต่อชุด การเริ่มจากโมเดลที่ฝึกก่อนได้เพิ่ม 5.6 จุด (claim 10) H-004 อาจติดป้ายชุดเล็กจากเอกสารการเงินช่วง in-sample เพื่อ fine-tune (interpretation ของเรา) แต่การติดป้ายต้องใช้คนเพื่อไม่ให้ LLM ใหญ่กลับเข้ามา

## Open questions
- F1 ของ GLiNER บนข้อความการเงิน (10-K, ข่าว) โดยเฉพาะชื่อบริษัท ยังไม่มีใน vault
- ช่วงวันที่ของข้อความใน Pile และข้อมูลฝึกของรุ่นที่ใช้จริง (claim 14)
- วิธีเชื่อมชื่อบริษัทกับ ticker แบบ point-in-time (ชื่อบริษัทเปลี่ยนได้)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[zaratiana-2024-gliner-explained]]
- paper: [[stepanov-2026-gliner-relex]] (ขยายไปดึงความสัมพันธ์) · [[bastakoti-2026-graph-rag-sentiment]] (ใช้ GLiNER กับข่าวหุ้น)
- hypothesis: [[H-004]]
