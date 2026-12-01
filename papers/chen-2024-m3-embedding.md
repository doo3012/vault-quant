---
type: paper
citekey: chen-2024-m3-embedding
title: "M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation"
authors: ["Jianlv Chen", "Shitao Xiao", "Peitian Zhang", "Kun Luo", "Defu Lian", "Zheng Liu"]
year: 2024
journal: "Findings of the Association for Computational Linguistics: ACL 2024"
pages: "2318-2335"
doi: "10.18653/v1/2024.findings-acl.137"
url: "https://aclanthology.org/2024.findings-acl.137"
working_paper: ""
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "โมเดลเดียวที่ให้ทั้ง dense, sparse และ multi-vector retrieval แล้วรวมคะแนนแบบถ่วงน้ำหนัก · บนเอกสารยาว sparse ชนะ dense ราว 10 คะแนน และ hybrid ดีที่สุด · น้ำหนัก hybrid เปลี่ยนตามงานโดยไม่บอกวิธีเลือก"
model: "claude-opus-5-5"
tags: [paper, embeddings, information-retrieval]
created: 2026-12-01
---

# M3-Embedding

> อ่านจากฉบับ ACL Anthology (`raw/pdf/chen-2024-m3-embedding.pdf` 18 หน้า sha256 `b16708f475d6…`) · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: fulltext** เลขหน้าที่อ้างคือเลข proceedings ที่พิมพ์บนหน้า (2318–2335) · **หน้า proceedings = pdf page + 2317**
> · อ่านเนื้อหาหลัก p. 2318–2326 ครบ · ภาคผนวก (p. 2329 ขึ้นไป) ไม่ได้อ่านละเอียด
> · ตัวเลขคัดจาก Table 1–6 และตรวจกับประโยครอบข้างแล้ว

## สรุป 3 บรรทัด
- เสนอโมเดลเดียวที่ให้คะแนน relevance ได้สามแบบ คือ dense ([CLS] embedding), sparse (น้ำหนักต่อ token) และ multi-vector แล้วรวมคะแนนด้วยน้ำหนัก w₁ w₂ w₃ (p. 2320–2321)
- บน MIRACL (ค้นภายใน 18 ภาษา) nDCG@10 เฉลี่ย: BM25 31.9 · M3 Dense 69.2 · Sparse 53.9 · รวมทั้งสามแบบ 71.5 (p. 2323 Table 1)
- บนเอกสารยาว MLDR: Sparse 62.2 ชนะ Dense 52.5 และรวมทั้งหมดได้ 65.0 · น้ำหนัก hybrid ที่ใช้ต่างจาก MIRACL มาก (p. 2325 Table 3)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | M3-Embedding รองรับกว่า 100 ภาษา ทั้ง dense, multi-vector และ sparse retrieval และรับข้อความยาวได้ถึง 8,192 token | fact | p. 2318–2319 |
| 2 | dense ใช้ [CLS] ที่ normalize แล้วให้คะแนนด้วย inner product · sparse ให้น้ำหนักต่อ token แล้วรวมเฉพาะคำที่อยู่ทั้งใน query และเอกสาร · multi-vector ใช้ late-interaction แบบ ColBERT | fact | p. 2321 |
| 3 | การค้นแบบ hybrid รวมคะแนนเป็น w₁·dense + w₂·sparse + w₃·multi-vector โดยผู้เขียนระบุว่าค่าน้ำหนักขึ้นกับงานปลายทาง | fact | p. 2321 สมการ (1) |
| 4 | self-knowledge distillation: ใช้คะแนนรวมของทั้งสามแบบเป็น teacher ของแต่ละแบบ เพราะ objective ของแต่ละแบบขัดกันได้ | fact | p. 2321–2322 |
| 5 | ข้อมูลฝึก: ข้อมูลไม่มีป้ายกำกับ 1.2 พันล้านคู่ข้อความ 194 ภาษา · ข้อมูลมีป้าย (อังกฤษ 8 ชุด จีน 7 ชุด) · ข้อมูลสังเคราะห์สำหรับเอกสารยาวที่ใช้ GPT-3.5 สร้างคำถาม | fact | p. 2320 |
| 6 | MIRACL nDCG@10 เฉลี่ย: BM25 31.9 · mE5large 66.6 · E5mistral-7b 63.4 · OpenAI-3 54.9 · M3 Dense 69.2 · Sparse 53.9 · Multi-vec 70.5 · Dense+Sparse 70.4 · All 71.5 | fact | p. 2323 Table 1 |
| 7 | MKQA (ข้ามภาษา) Recall@100 เฉลี่ย: BM25 39.9 · M3 Dense 75.1 · Sparse 45.3 · All 75.5 · ผู้เขียนอธิบายว่า sparse แย่เพราะ query กับเอกสารคนละภาษาแทบไม่มีคำร่วมกัน | fact | p. 2324 Table 2 |
| 8 | MLDR (เอกสารยาว) nDCG@10 เฉลี่ย: BM25 53.6 · M3 Dense 52.5 · Sparse 62.2 · Multi-vec 57.6 · Dense+Sparse 64.8 · All 65.0 | fact | p. 2325 Table 3 |
| 9 | น้ำหนัก hybrid ที่ใช้: MIRACL และ MKQA w₁ = 1, w₂ = 0.3 (เน้น dense) · MLDR Dense+Sparse w₁ = 0.2, w₂ = 0.8 (เน้น sparse) · paper ไม่ได้บอกว่าเลือกน้ำหนักเหล่านี้อย่างไร | fact | p. 2323–2325 |
| 10 | ablation: ถ้าไม่ใช้ self-knowledge distillation, Sparse บน MIRACL ลดจาก 53.9 เหลือ 36.7 ส่วน Dense ลดจาก 69.2 เหลือ 68.7 · ผู้เขียนตีความว่า dense กับ sparse ขัดกันเมื่อฝึกร่วมกัน และ distillation แก้ได้ | fact | p. 2325–2326 Table 5 |
| 11 | MCLS (แทรก [CLS] หลายตัวในเอกสารยาวแล้วเฉลี่ย) เพิ่ม MLDR จาก 41.2 เป็น 45.0 โดยไม่ต้องฝึกเพิ่ม | fact | p. 2323, 2325 Table 3 |
| 12 | ผู้เขียนยอมรับว่ายังต้องตรวจการใช้กับข้อมูลที่หลากหลายกว่านี้ เอกสารที่ยาวมาก และความต่างระหว่างภาษา | interpretation (ของผู้เขียน) | p. 2326 |
| 13 | บน MLDR BM25 (53.6) ได้สูงกว่า M3 Dense (52.5) เล็กน้อย ซึ่งเนื้อความไม่ได้พูดถึง · สอดคล้องกับ [[luan-2021-sparse-dense]] ว่า dense ขนาดคงที่เสียเปรียบกับเอกสารยาว | interpretation (ของเรา) | p. 2325 Table 3 |
| 14 | น้ำหนัก hybrid ที่ดีต่างกันมากระหว่างงาน ถ้านำ hybrid ไปใช้กับการเลือกคู่หุ้น น้ำหนักต้องกำหนดหรือปรับบนข้อมูล in-sample เท่านั้น และนับเป็น trial | interpretation (ของเรา) | p. 2321, 2323–2325 |

หน้า: proceedings p. = pdf page + 2317

## วิธีการ (data, universe, period, signal)
- **โมเดล:** XLM-RoBERTa ปรับด้วย RetroMAE แล้ว pre-train บนข้อมูลไม่มีป้าย จากนั้น fine-tune ด้วย self-knowledge distillation · ระหว่างฝึกใช้ w₁ = 1, w₂ = 0.3, w₃ = 1 (p. 2322)
- **การประเมิน:** MIRACL (18 ภาษา, nDCG@10) · MKQA (25 ภาษาค้นใน Wikipedia อังกฤษ ใช้ corpus จาก BEIR, Recall@100) · MLDR และ NarrativeQA (เอกสารยาว, nDCG@10) (p. 2323–2325)
- **baseline:** BM25 (ใช้ tokenizer เดียวกับ M3), mDPR, mContriever, mE5large, E5mistral-7b, OpenAI text-embedding-3-large (p. 2323)
- ไม่ใช่งานการเงิน ไม่มี universe หุ้นหรือต้นทุนการเทรด

## ใช้กับงานเราอย่างไร
- เสริมหน้า [[embeddings]] เป็นชิ้นที่สามที่ชี้ว่า sparse ได้เปรียบกับเอกสารยาว (ต่อจาก [[luan-2021-sparse-dense]] และ [[thakur-2021-beir]]) และ hybrid ชนะแต่ละแบบเดี่ยว
- ถ้า [[H-002]] จะเพิ่มวิธี hybrid (co-holdings + cosine) paper นี้ชี้ว่าน้ำหนักที่ดีเปลี่ยนตามงาน จึงต้องกำหนดวิธีเลือกน้ำหนักล่วงหน้า (interpretation ของเรา)
- ต่างจากงานเรา: เป็นโมเดลข้อความหลายภาษาขนาดใหญ่ที่ฝึกด้วยข้อมูลหลายพันล้านคู่ ไม่มีส่วนที่ใช้กับข้อมูลการถือหุ้นได้ตรงๆ

## Open questions
- น้ำหนัก hybrid ของแต่ละ benchmark เลือกจากข้อมูลชุดไหน ถ้าปรับบนชุดทดสอบ ผลของ hybrid อาจดีเกินจริง
- ภาคผนวก (Appendix C) มีผลละเอียดเพิ่ม ยังไม่ได้อ่าน

## เกี่ยวข้องกับ
- concept: [[embeddings]]
- บทความ: [[chen-2024-m3-embedding-explained]]
- paper: [[luan-2021-sparse-dense]] · [[thakur-2021-beir]]
