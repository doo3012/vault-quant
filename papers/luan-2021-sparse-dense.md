---
type: paper
citekey: luan-2021-sparse-dense
title: "Sparse, Dense, and Attentional Representations for Text Retrieval"
authors: ["Yi Luan", "Jacob Eisenstein", "Kristina Toutanova", "Michael Collins"]
year: 2021
journal: "Transactions of the Association for Computational Linguistics"
volume: 9
pages: "329-345"
doi: "10.1162/tacl_a_00369"
url: "https://doi.org/10.1162/tacl_a_00369"
working_paper: "arXiv:2005.00181v3 (16 Feb 2021)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "dense dual encoder (BERT) ขนาดคงที่จับการซ้อนของคำได้แย่ลงเมื่อเอกสารยาวขึ้น และบางงานแพ้ BM25 · เสนอ multi-vector encoder (ME-BERT) และ hybrid ที่รวมคะแนน sparse กับ dense ด้วยน้ำหนักเดียว ซึ่งดีที่สุดหรือเกือบดีที่สุดทุกงาน"
model: "claude-opus-5-5"
tags: [paper, embeddings, information-retrieval]
created: 2026-12-01
---

# Sparse, Dense, and Attentional Representations for Text Retrieval

> อ่านจากฉบับ arXiv v3 (16 Feb 2021) `raw/pdf/luan-2021-sparse-dense-wp.pdf` 16 หน้า sha256 `f40e82a15ea8…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ฉบับตีพิมพ์คือ TACL 9: 329–345 ซึ่งเราไม่ได้อ่าน ตัวเลขอาจต่างกัน
> · **ไฟล์ arXiv ไม่มีเลขหน้าพิมพ์** เลขหน้าที่อ้างจึงเป็นลำดับหน้า PDF (p. N = pdf page N) และเทียบกับเลขหน้า TACL ไม่ได้
> · ตัวเลขผลคัดจากเนื้อความและตาราง ตรวจตัวเลขใน Table 3 กับประโยคบรรยายรอบข้างแล้ว

## สรุป 3 บรรทัด
- ผู้เขียนพิสูจน์และทดลองว่า dense encoder ขนาดคงที่ต้องใช้มิติมากขึ้นเรื่อยๆ เมื่อเอกสารยาวขึ้น จึงจะรักษาการจัดอันดับแบบ sparse (BM25) ไว้ได้ (p. 2–5)
- บนงานหา passage ที่มีคำค้นอยู่จาก 3 ล้านเอกสาร ที่ความยาว 400 token: BM25-bi 94.5 MRR@10 เทียบกับ DE-BERT-768 63.0 (p. 9, 16 Table 3)
- hybrid ที่รวมคะแนน sparse กับ dense ด้วยน้ำหนักเดียวชนะทั้งสองส่วนประกอบ และได้เปรียบมากขึ้นเมื่อเอกสารยาวขึ้น (p. 8–10)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | dual encoder ให้คะแนนเอกสารด้วย inner product ระหว่าง encoding ของ query กับของเอกสาร ใช้กับคลังขนาดใหญ่ได้เพราะค้น nearest neighbor ได้เร็ว ส่วน cross-attention แม่นกว่าแต่ช้าเกินไปสำหรับการค้นทั้งคลัง | fact | p. 1–2, 12 |
| 2 | ผู้เขียนแบ่งงานค้นเป็นสองส่วน คือ ตรวจการซ้อนของคำแบบตรงตัว (sparse ทำได้ดี) และวัดความคล้ายเชิงความหมาย (dense ที่เรียนมาทำได้ดีกว่า) | interpretation (ของผู้เขียน) | p. 1–2 |
| 3 | Figure 1: BM25 ชนะ dual encoder จาก BERT ได้ โดยเฉพาะกับเอกสารยาวและงานที่ต้องตรวจการซ้อนของคำแบบตรงตัว | fact | p. 1–2 Figure 1 |
| 4 | ทฤษฎี: ขนาด random projection ที่พอจะรักษาการจัดอันดับระหว่างเอกสารสองชิ้นขึ้นกับ normalized margin · สำหรับ boolean inner product ขนาดที่พอโตเป็นเส้นตรงตามจำนวนคำไม่ซ้ำในเอกสารที่ยาวที่สุด | fact | p. 3–4 Lemma 1, Corollary 2 |
| 5 | บน TREC-CAR ขอบเขตทางทฤษฎีแน่นถึงระดับค่าคงที่ และมิติขั้นต่ำโตเป็นเส้นตรงกับ (ε²/2 − ε³/3)⁻¹ | fact | p. 4 Figure 2 |
| 6 | normalized margin ลดลงเมื่อเอกสารยาวขึ้น · ค่าต่ำสุดของ BM25 คือ 6.8e-06 เทียบกับ 0.0169 ของ boolean inner product · มิติที่ต้องใช้เพื่อให้ได้ recall@10 ที่ต้องการเพิ่มตามความยาวเอกสาร | fact | p. 4–5 Figure 3 |
| 7 | ผู้เขียนตีความว่าผลทางทฤษฎีทั่วไปชี้ว่า dual encoder ขนาดคงที่มีขีดจำกัดเมื่อเอกสารยาวขึ้น แต่ระบุข้อจำกัดของข้อโต้แย้งเอง เช่น ข้อมูลจริงอาจ encode ง่ายกว่ากรณีเลวร้ายที่สุด และ encoder ที่เรียนมาอาจ generalize ได้มากพอจะชดเชย | interpretation (ของผู้เขียน) | p. 5 |
| 8 | ME-BERT แทนเอกสารด้วย m เวกเตอร์ และใช้ inner product สูงสุดเป็นคะแนน ยังค้นด้วย approximate nearest neighbor ได้ · ใช้ m = 8 ใน §5–6 และ m = 3–4 ใน §7 | fact | p. 6, 8, 10 |
| 9 | hybrid รวมคะแนนของระบบ sparse กับ dense แบบเชิงเส้นด้วยน้ำหนัก λ ตัวเดียวที่ปรับบน development set และค้นโดย re-rank ผู้สมัครอันดับต้นจากทั้งสองระบบ | fact | p. 8 |
| 10 | งาน ICT (หา passage ที่มีคำค้น จาก 3 ล้านเอกสาร) MRR@10 ที่ความยาว 50 → 400: DE-BERT-768 90.2 → 63.0 · BM25-uni 92.1 → 81.8 · BM25-bi 98.0 → 94.5 · HYBRID-ME-BERT-bi 99.3 → 96.1 | fact | p. 9 Figure 4 · p. 16 Table 3 |
| 11 | งาน Natural Questions (ค้นจาก Wikipedia) recall@400 tokens ที่ความยาว 400: HYBRID-ME-BERT-uni 42.9 · ME-BERT-768 34.4 · DE-BERT-768 32.2 · BM25-uni 30.1 · ประโยชน์จากการเติม BM25 เพิ่มขึ้นเมื่อเอกสารยาวขึ้น | fact | p. 9–10 · p. 16 Table 3 |
| 12 | MS MARCO dev MRR@10 (passage / document) แบบ retrieval: BM25 0.167 / 0.249 · DE-BERT 0.302 / 0.288 · ME-BERT 0.334 / 0.333 · ME-HYBRID 0.338 / 0.346 · ความต่างระหว่าง DE-BERT, ME-BERT และ hybrid มีนัยสำคัญทางสถิติ (Wilcoxon p < .0001) | fact | p. 10 Table 1, p. 11 |
| 13 | ต้นทุน: index ของ DE-BERT 34.2GB · ME-BERT ใหญ่กว่าราว 3 เท่า · เวลาสร้าง index 1.52 ชม. เทียบกับ 3.02 ชม. | fact | p. 12 |
| 14 | งานนี้ให้หลักฐานเชิงทดลองกับข้อสรุปว่า dense ไม่ได้ดีกว่า sparse ทุกงาน ซึ่งบทความภาพรวม [[acumen-dense-sparse-embeddings-2024]] อ้างกลับกันโดยไม่มีหลักฐาน | interpretation (ของเรา) | p. 1–2, 9–10 |
| 15 | ถ้านำไปเทียบกับการเลือกคู่หุ้น วิธี hybrid (รวมคะแนนจากการถือร่วมโดยตรงกับคะแนน cosine จาก embedding ด้วยน้ำหนักเดียว) ทำได้ตรงไปตรงมา แต่ paper ทดสอบเฉพาะงานค้นข้อความ ยังไม่มีหลักฐานกับข้อมูลการเงิน | open question | p. 8 |

เลขหน้า: ไฟล์ arXiv ไม่พิมพ์เลขหน้า ใช้ pdf page

## วิธีการ (data, universe, period, signal)
- **ทฤษฎี:** random projection (Gaussian / Rademacher) และ normalized margin ทดสอบเชิงประจักษ์บน TREC-CAR (p. 2–5)
- **งานทดลอง:** (1) ICT จาก Wikipedia: 1 ล้าน query, คลัง 3 ล้านเอกสารต่อความยาว, มีเอกสารหลอกที่ต่างกัน 1–2 token (p. 8) · (2) Natural Questions: คลัง Wikipedia 10.2–39 ล้าน passage แล้วแต่ความยาว (p. 9) · (3) MS MARCO passage (~8.8 ล้าน) และ document (~3 ล้าน) (p. 10)
- **โมเดล:** BM25-uni / BM25-bi (gensim default) · DE-BERT-k (k = 32–768) · ME-BERT · Cross-Attention (ใช้ re-rank เท่านั้น) · hybrid (p. 7–8)
- **การฝึก:** cross-entropy กับ negative 7 ตัวจากรายการ 200 ตัว (BM25 100 + สุ่ม 100) และ in-batch negatives รวม 1024 ต่อ batch (p. 8)
- ไม่ใช่งานการเงิน ไม่มี universe หุ้น ช่วงตลาด หรือต้นทุนการเทรด

## ใช้กับงานเราอย่างไร
- เป็นหลักฐานเชิงทดลองชิ้นแรกใน vault เรื่อง sparse vs dense ใช้กับหน้า [[embeddings]] และข้อขัดแย้งที่บันทึกไว้ที่นั่น
- ให้วิธี hybrid ที่ใช้ได้จริงซึ่งบทความภาพรวมของ Acumen ไม่ได้อธิบาย
- สำหรับ [[H-002]]: baseline ฝั่ง sparse (co-holdings) อาจไม่แพ้ dense ทุกกรณี และอาจรวมกันได้ (interpretation ของเรา ยังไม่ได้ทดสอบ)
- ต่างจากงานเรา: paper วัดคุณภาพการค้นข้อความ (MRR, recall) ส่วนงานเราวัดผลตอบแทนสุทธิของคู่หุ้น · ข้อมูลเป็นข้อความยาวหลายร้อย token ส่วนพอร์ตเป็นเซตของหุ้น

## Open questions
- "ความยาวเอกสาร" ในงานนี้เทียบได้กับอะไรในข้อมูล holdings (จำนวนหุ้นในพอร์ต? จำนวนผู้ถือหุ้นต่อหุ้น?) ยังไม่ชัด อย่าเพิ่งยกข้อสรุปเรื่องความยาวมาใช้ตรงๆ
- ตัวเลขใน TACL ต่างจาก arXiv v3 หรือไม่
- เนื้อความ p. 9 บอกว่า multi-vector ชนะ BM25-uni ทุกความยาวบนงาน ICT แต่ Table 3 (p. 16) แสดง ME-BERT-64 ที่ความยาว 400 ได้ 72.8 ต่ำกว่า BM25-uni 81.8 (และเท่ากันที่ 84.6 ความยาว 200) ข้อความจึงจริงเฉพาะ ME-BERT-768

## เกี่ยวข้องกับ
- concept: [[embeddings]] · [[asset-embeddings]]
- บทความ: [[luan-2021-sparse-dense-explained]]
- source: [[acumen-dense-sparse-embeddings-2024]]
