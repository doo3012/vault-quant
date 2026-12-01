---
type: paper
citekey: kumar-2026-finreflectkg
title: "FinReflectKG -- HalluBench: GraphRAG Hallucination Benchmark for Financial Question Answering Systems"
authors: ["Mahesh Kumar", "Bhaskarjit Sarmah", "Stefano Pasquali"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2603.20252"
url: "https://arxiv.org/abs/2603.20252"
working_paper: "arXiv:2603.20252v1 (11 Mar 2026) · หน้าแรกระบุ Preprint · ผู้เขียนสังกัด Domyn Inc"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "benchmark ตรวจ hallucination ใน QA ที่ใช้ triplet จาก LLM บน 10-K ของ S&P 100 (755 ตัวอย่าง) · เมื่อใส่ triplet ที่ไม่ได้ตรวจ ตัวตรวจส่วนใหญ่แย่ลง (MCC ลด 34–84%) ยกเว้นแบบ embedding (9–13%) · ข้อผิดพลาดของ triplet ที่พบบ่อยที่สุดคือเวลาไม่ตรง · LLM judge เชื่อ triplet มากกว่าข้อความ"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, finance]
created: 2026-12-01
---

# FinReflectKG -- HalluBench: GraphRAG Hallucination Benchmark for Financial Question Answering Systems

> อ่านจาก arXiv v1 (11 Mar 2026) `raw/pdf/kumar-2026-finreflectkg-wp.pdf` 16 หน้า sha256 `81ee67048769…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** หน้าแรกระบุว่าเป็น preprint ตัวเลขอาจต่างจากฉบับตีพิมพ์ (ถ้ามี)
> · เลขหน้าที่พิมพ์ท้ายหน้า = pdf page · อ่านครบทุกหน้ารวมภาคผนวก prompt
> · ชุดข้อมูลยังไม่เผยแพร่ ("upon publication" p. 7) จึงตรวจตัวอย่างไม่ได้

## สรุป 3 บรรทัด
- สร้าง benchmark 755 คู่คำถาม–คำตอบจาก 10-K ปีงบ 2024 ของบริษัท S&P 100 (57 บริษัท) โดย Qwen-235B ดึง triplet และสร้างคำถาม แล้วคนติดป้ายว่า grounded (513) หรือ hallucinated (242) (p. 4–8 Table 2)
- เทียบตัวตรวจ hallucination 6 กลุ่มในสองเงื่อนไข มีกับไม่มี triplet: ไม่มี triplet LLM judge (Qwen) ดีสุด MCC 0.505 · มี triplet MCC ลดเหลือ 0.205 ส่วนแบบ embedding ลดน้อยสุด 0.317 → 0.288 (p. 8 Table 3)
- ข้อผิดพลาดของ triplet ที่พบบ่อยที่สุดคือเวลาไม่ตรง และ LLM judge มักเชื่อ triplet มากกว่าข้อความแม้ทั้งสองขัดกัน (p. 10)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ข้อมูล: 10-K ปีงบ 2024 ของบริษัท S&P 100 · triplet ดึงด้วย FinReflectKG (Qwen-235B แบบ reflection มี LLM วิจารณ์และแก้) schema 24 ชนิด entity 29 ชนิดความสัมพันธ์ · ตัวเลขเก็บพร้อมหน่วยและงวดในรูป VALUE-UNIT-PERIOD · triplet ไม่ได้ตรวจด้วยคน | fact | p. 4, 6 |
| 2 | ผู้เขียนตั้งใจใช้กลไกตรวจ triplet ของ FinReflectKG แบบหลวมๆ เพื่อให้เหลือข้อผิดพลาดตามธรรมชาติไว้ทดสอบความทนทานของตัวตรวจ | interpretation (ของผู้เขียน) | p. 2, 10 |
| 3 | การสร้างชุดข้อมูล: เลือกหน้าที่มี triplet ≥ 10 · สุ่ม triplet 5–7 ตัวต่อหน้าให้ Qwen-3-235B สร้างคำถาม ได้ราว 5,000 คู่ · Qwen-235B คัด Keep/Drop · เลือก 300 หน้าที่มีอย่างน้อยหนึ่งคู่ถูก Drop (negative sampling) ได้ 1,302 คู่ · คนตรวจแล้วเหลือ 755 | fact | p. 4–7 |
| 4 | ติดป้ายโดยพนักงานวิจัย AI 9 คน ตัวอย่างละ 1 คน (ไม่มีการวัดความตรงกันระหว่างผู้ติดป้าย) · 471 คู่ (36.2%) ถูกตัดเพราะไม่มีคนตรวจ · ผลสุดท้าย grounded 513 (68%) hallucinated 242 (32%) จาก 57 บริษัท | fact | p. 7–8 Table 2 |
| 5 | ตัวตรวจ: LLM judge (Qwen-3-235B, GPT-OSS-120B), Lynx-8B ที่ fine-tune, NLI DeBERTa-v3, Vectara classifier, LettuceDetect (ระดับ span), embedding similarity (Qwen3-Embedding-0.6B, Stella-400M) | fact | p. 5–6 |
| 6 | ค่าเกณฑ์ของทุกตัวตรวจเลือกค่าที่ดีที่สุดบนข้อมูล 755 ตัวอย่างชุดเดียวกับที่รายงานผล (0.05–0.95 ทีละ 0.05) ไม่มีชุดแยกสำหรับเลือกเกณฑ์ | fact | p. 8 |
| 7 | Table 3 (ไม่มี / มี triplet): Qwen judge F1 0.863 / 0.818 MCC 0.505 / 0.205 · GPT-OSS MCC 0.493 / 0.159 · Vectara MCC 0.435 / 0.242 · LettuceDetect MCC 0.343 / 0.054 · Qwen embedding MCC 0.317 / 0.288 · Stella MCC 0.304 / 0.264 · NLI MCC 0.177 / 0.117 | fact | p. 8 Table 3 |
| 8 | F1 ใน Table 3 ใกล้ค่าของตัวตรวจที่ตอบ "grounded" ทุกข้อ ซึ่งได้ F1 0.809 จากสัดส่วน 513:242 · NLI ได้ F1 0.809 พอดีและผู้เขียนระบุว่าทาย grounded 98% · ตัววัดที่แยกตัวตรวจได้คือ MCC ไม่ใช่ F1 | interpretation (ของเรา) | p. 8 Table 3, p. 10 · คำนวณด้วยสคริปต์ด้านล่าง |
| 9 | MCC ลดลงเมื่อใส่ triplet (คำนวณจาก Table 3): Lynx 50.5% · Qwen judge 59.4% · GPT-OSS 67.7% · NLI 33.9% · Vectara 44.4% · LettuceDetect 84.3% · Qwen embedding 9.1% · Stella 13.2% · abstract เขียนช่วง 44–84% ซึ่งไม่รวม NLI | fact / interpretation (ของเรา) | p. 1, 8 Table 3, p. 10 |
| 10 | Table 4: กรณีที่ใส่ triplet แล้วคำตอบของตัวตรวจเปลี่ยน ส่วนใหญ่เปลี่ยนไปทางผิด เช่น Qwen judge ช่วย 20 ทำให้ผิด 93 (สุทธิ −73) · embedding ช่วย 22 ทำให้ผิด 31 (สุทธิ −9) | fact | p. 10 Table 4 |
| 11 | ข้อผิดพลาดของ triplet ที่พบจากการตรวจด้วยมือ: (1) เวลาไม่ตรง (พบบ่อยที่สุด) (2) entity ที่ถูกแต่งขึ้น (3) ตัวเลขผิดและข้อมูลปนข้ามบริบท · ยังไม่ได้นับสัดส่วนของแต่ละแบบทั้งชุดข้อมูล | fact | p. 10 |
| 12 | ผู้เขียนตีความว่า LLM judge เชื่อสัญญาณที่มีโครงสร้าง (triplet) มากกว่าข้อความ แม้ triplet ขัดกับข้อความ จึงขยายผลของข้อผิดพลาดในการดึง triplet | interpretation (ของผู้เขียน) | p. 10 |
| 13 | สถิติ: Cochran's Q 132.63 (ไม่มี triplet) และ 73.85 (มี triplet) p < 0.001 · McNemar (Holm-Bonferroni) คู่ที่ต่างอย่างมีนัยสำคัญ 29/55 และ 9/55 · บอกว่าทำ bootstrap CI 10,000 รอบ แต่ไม่ได้แสดงช่วงในตาราง | fact | p. 8, 10 Table 5 |
| 14 | ข้อจำกัดที่ผู้เขียนยอมรับ: ผู้ติดป้ายไม่ใช่ผู้เชี่ยวชาญการเงิน · เป็นคำถามแบบดึงคำตอบตรงจากข้อความ ไม่มีการคำนวณหรือหลายขั้น · ยังไม่ได้วัดคุณภาพของ triplet ทั้งชุด | interpretation (ของผู้เขียน) | p. 10–11 |
| 15 | ถ้า H-004 ใช้โมเดลดึงความสัมพันธ์จาก 10-K ข้อผิดพลาดเรื่องเวลาเป็นความเสี่ยงหลัก เพราะ graph point-in-time ต้องรู้ว่าข้อมูลแต่ละชิ้นเป็นของงวดไหนและเผยแพร่เมื่อไร · paper นี้วัดเฉพาะ triplet จาก LLM ใหญ่ ไม่ได้วัดโมเดลเล็กแบบที่ H-004 จะใช้ | interpretation (ของเรา) | p. 4, 10 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

claim 8–9 คำนวณด้วยสคริปต์ Python: F1 ของตัวตรวจที่ตอบ grounded ทุกข้อ = 2 × 513 / (2 × 513 + 242) = 0.809 · MCC ที่ลดลง = 1 − (MCC มี triplet / MCC ไม่มี triplet) จากค่าใน Table 3

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** 10-K ปีงบ 2024 ของบริษัท S&P 100 ชุดสุดท้าย 57 บริษัท 755 ตัวอย่าง (p. 6–8)
- **การสร้าง triplet และคำถาม:** Qwen-235B / Qwen-3-235B ทั้งดึง triplet สร้างคำถาม และคัดกรอง (p. 4–7)
- **ป้ายกำกับ:** คน 9 คน ตัวอย่างละ 1 คน ตามกติกาว่าคำตอบต้องมีทั้ง triplet และข้อความรองรับ (p. 5, 7)
- **การประเมิน:** F1, MCC, ROC-AUC, PR-AUC ที่เกณฑ์ดีที่สุด · Cochran's Q และ McNemar (p. 8, 10)
- ไม่มีราคา ผลตอบแทน หรือ signal เทรด · ไม่มีมิติเวลาข้ามปี (ใช้ปีงบเดียว)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ในฐานะหลักฐานว่า triplet ที่ดึงอัตโนมัติจาก 10-K ผิดได้อย่างไร ดูหน้า [[retrieval-augmented-generation]] และ [[look-ahead-bias]]
- **ข้อผิดพลาดเรื่องเวลา** (claim 11) สอดคล้องกับปัญหา point-in-time ที่โปรโตคอล v1 ข้อ 2 ออกแบบไว้ ถ้า H-004 ดึงความสัมพันธ์จาก 10-K ต้องตรวจว่าแต่ละความสัมพันธ์ผูกกับงวดและวันเผยแพร่ที่ถูก (interpretation ของเรา)
- **บทเรียนเรื่องตัววัด:** เมื่อคลาสไม่สมดุล F1 ดูดีได้แม้ตัวตรวจแทบไม่ทำอะไร (claim 8) · ถ้าใช้ตัววัดจำแนกในงานเรา (เช่น สัดส่วนคู่ที่ spread กลับสู่ค่าเฉลี่ย ในโปรโตคอล v1 ข้อ 9) ต้องเทียบกับค่าที่ได้จากการเดาแบบง่ายเสมอ (interpretation ของเรา)
- **การเลือกค่าเกณฑ์บนชุดที่รายงานผล** (claim 6) คือสิ่งที่โปรโตคอล v1 ข้อ 4 ห้าม
- ต่างจากงานเรา: เป็น benchmark ของการตรวจคำตอบ ไม่ได้สร้างความสัมพันธ์ระหว่างบริษัท และใช้ LLM ใหญ่ดึง triplet ซึ่งขอบเขตของ H-004 ไม่ใช้

## Open questions
- triplet ที่ดึงด้วยโมเดลเล็ก (เช่น GLiNER แบบที่ [[bastakoti-2026-graph-rag-sentiment]] ใช้) ผิดเรื่องเวลาบ่อยกว่าหรือน้อยกว่า LLM ใหญ่
- สัดส่วนของข้อผิดพลาดแต่ละแบบในทั้งชุดข้อมูล (claim 11)
- ช่วงความเชื่อมั่นแบบ bootstrap ที่ผู้เขียนบอกว่าคำนวณ แต่ไม่ได้แสดง (claim 13)
- ผลจะเปลี่ยนไหมถ้าเลือกเกณฑ์บนชุดแยก (claim 6)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[kumar-2026-finreflectkg-explained]]
- paper: [[barry-2025-graphrag-finance]] (hallucination ใน RAG บน filing) · [[edge-2024-graphrag]] · [[han-2026-rag-vs-graphrag]]
- hypothesis: [[H-004]]
