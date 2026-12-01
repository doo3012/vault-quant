---
type: paper
citekey: thakur-2021-beir
title: "BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models"
authors: ["Nandan Thakur", "Nils Reimers", "Andreas Rücklé", "Abhishek Srivastava", "Iryna Gurevych"]
year: 2021
journal: ""
doi: "10.48550/arXiv.2104.08663"
url: "https://arxiv.org/abs/2104.08663"
working_paper: "arXiv:2104.08663v4 (21 Oct 2021) · ระบุบนหน้าแรกว่า Preprint. Under review."
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "benchmark 18 ชุดข้อมูลสำหรับวัดการค้นเอกสารนอกโดเมนที่ฝึก · BM25 เป็น baseline ที่แข็ง dense หลายตัวแพ้ BM25 เฉลี่ย · ผลในโดเมนที่ฝึกไม่ได้บอกผลนอกโดเมน · ชุดประเมินที่สร้างด้วยวิธี lexical ลำเอียงไปทาง lexical"
model: "claude-opus-5-5"
tags: [paper, embeddings, information-retrieval, benchmark]
created: 2026-12-01
---

# BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models

> อ่านจากฉบับ arXiv v4 (21 Oct 2021) `raw/pdf/thakur-2021-beir-wp.pdf` 24 หน้า sha256 `1925755aeb62…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** หน้าแรกระบุว่า "Preprint. Under review." ตัวเลขอาจต่างจากฉบับตีพิมพ์ (ถ้ามี)
> · เลขหน้าที่พิมพ์ท้ายหน้า = pdf page · อ่านเนื้อหาหลัก p. 1–15 ครบ · ภาคผนวก p. 16–24 อ่านเฉพาะ Appendix B (ข้อจำกัด) และ Appendix H (ความยาวเอกสาร / cosine vs dot product)
> · ตัวเลขใน Table 2 ตรวจกับประโยคบรรยายรอบข้างแล้ว

## สรุป 3 บรรทัด
- ผู้เขียนรวม 18 ชุดข้อมูลจาก 9 งานค้นเอกสาร เพื่อวัดว่าระบบค้นที่ฝึกบนข้อมูลหนึ่งทำงานกับข้อมูลที่ไม่เคยเห็นได้แค่ไหน (zero-shot) โดยวัดด้วย nDCG@10 (p. 2, 4–5)
- เทียบกับ BM25 โดยเฉลี่ย: BM25+CE (re-rank ด้วย cross-encoder) +11% · ColBERT +2.5% · docT5query +1.6% · dense ดีที่สุด TAS-B −2.8% · DPR −47.7% (p. 7 Table 2)
- ผลในโดเมนที่ฝึก (MS MARCO) ไม่ได้บอกผลนอกโดเมน และชุดประเมินที่สร้างด้วยระบบ lexical ทำให้ dense เสียเปรียบ (p. 6, 8–9)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | BEIR มี 18 ชุดข้อมูลภาษาอังกฤษจาก 9 งาน · คลังเอกสาร 3.6k ถึง 15M ชิ้น · query ยาวเฉลี่ย 3–192 คำ · เอกสารยาวเฉลี่ย 11–635 คำ | fact | p. 2, 4 Table 1 |
| 2 | ใช้ nDCG@10 เป็นตัววัดเดียวทุกชุดข้อมูล เพราะรองรับทั้ง relevance แบบ binary และแบบหลายระดับ | fact | p. 5 |
| 3 | เทียบ 10 ระบบใน 5 กลุ่ม: lexical (BM25) · sparse (DeepCT, SPARTA, docT5query) · dense (DPR, ANCE, TAS-B, GenQ) · late-interaction (ColBERT) · re-ranking (BM25+CE) | fact | p. 5–6 |
| 4 | ผลเฉลี่ยเทียบ BM25: DeepCT −27.9% · SPARTA −20.3% · docT5query +1.6% · DPR −47.7% · ANCE −7.4% · TAS-B −2.8% · GenQ −3.6% · ColBERT +2.5% · BM25+CE +11% | fact | p. 7 Table 2 |
| 5 | บน MS MARCO (โดเมนที่ฝึก) BM25 แพ้ระบบ neural 7–18 คะแนน แต่บนชุดอื่นของ BEIR เป็น baseline ที่ชนะระบบซับซ้อนหลายตัว | fact | p. 6 |
| 6 | BM25+CE ชนะ BM25 ใน 16 จาก 18 ชุด · ColBERT 9/18 · docT5query 11/18 ตามเนื้อความ | fact | p. 7 |
| 7 | dense แพ้ BM25 ชัดเมื่อโดเมนต่างจากที่ฝึกมาก (เช่น BioASQ) หรืองานต่างไป (เช่น Touché-2020) · DPR ซึ่งไม่ได้ฝึกบน MS MARCO แย่ที่สุด | fact | p. 7 |
| 8 | ชุดข้อมูลการเงิน FiQA-2018 (nDCG@10): BM25 0.236 · TAS-B 0.300 · GenQ 0.308 · ColBERT 0.317 · BM25+CE 0.347 · DPR 0.112 | fact | p. 7 Table 2 |
| 9 | บน DBPedia 1 ล้านเอกสาร: BM25 20ms บน CPU index 0.4GB · TAS-B 14ms บน GPU / 125ms บน CPU index 3GB · BM25+CE 450ms บน GPU · ColBERT 350ms index 20GB · ColBERT ต้องใช้ราว 900GB กับ BioASQ เทียบกับ BM25 18GB | fact | p. 8 Table 3 |
| 10 | annotation selection bias บน TREC-COVID: Hole@10 (สัดส่วนผลอันดับต้นที่ไม่เคยถูกตรวจ) BM25 6.4% · ANCE 14.4% · TAS-B 31.8% · หลังผู้เขียนตรวจเพิ่ม 980 คู่ ANCE ขึ้นจาก 0.654 เป็น 0.735 ส่วน docT5query จาก 0.713 เป็น 0.714 | fact | p. 8–9 Table 4 |
| 11 | โมเดลที่เหมือนกันทุกอย่างยกเว้น similarity function: dot product ดีกว่า cosine 15.3 คะแนนบน TREC-COVID แต่แย่กว่าในชุดส่วนใหญ่ และ cosine ชอบดึงเอกสารที่สั้นกว่า | fact | p. 21 Appendix H |
| 12 | ผู้เขียนสรุปว่าไม่มีวิธีใดชนะทุกชุดข้อมูล BM25 ยังเป็น baseline ที่แข็งสำหรับ zero-shot และการคำนวณแบบ cross-attention ดูสำคัญต่อการ generalize นอกโดเมน | interpretation (ของผู้เขียน) | p. 2, 7, 9 |
| 13 | ผู้เขียนคาดว่า TAS-B generalize ดีที่สุดในกลุ่ม dense เพราะ loss และการ distill จาก teacher หลายตัว (ผู้เขียนใช้คำว่า speculate) | interpretation (ของผู้เขียน) | p. 7 |
| 14 | บทเรียนต่องานใน vault: (ก) ผลในข้อมูลที่ใช้ฝึกไม่ได้บอกผลนอกตัวอย่าง ตรงกับกติกา out-of-sample ของ pack quant (ข) ถ้านิยาม "คู่ที่ถูก" ด้วยวิธีใดวิธีหนึ่ง (เช่น industry หรือ co-holdings) การประเมินจะลำเอียงไปทางวิธีนั้น (ค) การเลือก cosine หรือ dot product เปลี่ยนผลได้ ต้องกำหนดล่วงหน้า | interpretation (ของเรา) | p. 6, 8–9, 21 |
| 15 | BEIR อ้าง hybrid lexical-dense รวมถึง [[luan-2021-sparse-dense]] (p. 3) แต่ไม่ได้ประเมิน hybrid ใน benchmark · และเนื้อความบอกว่า docT5query ชนะ BM25 11/18 ขณะที่ Figure 3 แสดง 12 | open question | p. 3, 7, 8 Figure 3 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** 18 ชุดข้อมูล zero-shot + MS MARCO สำหรับผลในโดเมน · งาน: fact checking, citation prediction, duplicate question, argument retrieval, news, QA, tweet, bio-medical, entity retrieval (p. 2–4)
- **ระบบ:** checkpoint ที่เผยแพร่แล้ว ส่วนใหญ่ฝึกบน MS MARCO · ตัดเอกสารที่ 512 word pieces · BM25 ใช้ Anserini ค่าเริ่มต้น (k=0.9, b=0.4) (p. 5–6)
- **ตัววัด:** nDCG@10 ด้วย pytrec_eval · เวลาวัดบน 1 ล้านเอกสารของ DBPedia (p. 5, 8)
- **การตรวจ bias:** ตรวจ relevance เพิ่ม 980 คู่ใน TREC-COVID โดยไม่รู้ว่าระบบไหนดึงมา (p. 9)
- ไม่ใช่งานการเงิน ยกเว้นชุด FiQA-2018 ซึ่งเป็น QA เชิงความเห็นด้านการเงิน (p. 18)

## ใช้กับงานเราอย่างไร
- เสริมหน้า [[embeddings]]: หลักฐานกว้างกว่า [[luan-2021-sparse-dense]] ว่า dense ไม่ได้ดีกว่า sparse ทุกงาน แต่ใน FiQA (การเงิน) dense ที่ฝึกดีชนะ BM25
- สำหรับ [[H-002]] ในโปรเจกต์ [[statarb-research]]: ต้องกำหนด similarity function (H-002 ใช้ cosine) และ benchmark ที่ไม่ลำเอียงไปทางวิธีใดวิธีหนึ่งก่อนทดสอบ
- ต่างจากงานเรา: benchmark นี้วัดคุณภาพการค้นข้อความด้วย relevance ที่คนตัดสิน ส่วนงานเราวัดด้วยผลตอบแทนของคู่หุ้น ซึ่งไม่มีปัญหา annotation bias แต่มีปัญหา look-ahead และ multiple testing แทน

## Open questions
- เนื้อความ p. 7 บอกว่า docT5query ชนะ BM25 11/18 แต่ Figure 3 (p. 8) แสดงแท่งชนะ 12 อาจนับต่างกันเรื่องเสมอหรือรวม MS MARCO
- hybrid sparse-dense จะได้ผลอย่างไรบน BEIR paper ไม่ได้ทดสอบ
- ฉบับตีพิมพ์ (ถ้ามี) ตัวเลขเปลี่ยนจาก arXiv v4 หรือไม่

## เกี่ยวข้องกับ
- concept: [[embeddings]]
- บทความ: [[thakur-2021-beir-explained]]
- paper: [[luan-2021-sparse-dense]]
- hypothesis: [[H-002]]
