---
type: paper
citekey: rasmussen-2025-zep-graphiti
title: "Zep: A Temporal Knowledge Graph Architecture for Agent Memory"
authors: ["Preston Rasmussen", "Pavlo Paliychuk", "Travis Beauvais", "Jack Ryan", "Daniel Chalef"]
year: 2025
journal: ""
doi: "10.48550/arXiv.2501.13956"
url: "https://arxiv.org/abs/2501.13956"
working_paper: "arXiv:2501.13956v1 (20 Jan 2025) · ผู้เขียนทั้งหมดสังกัด Zep AI · ไม่ระบุว่าผ่าน peer review"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "Zep/Graphiti เป็น knowledge graph แบบ bi-temporal สำหรับหน่วยความจำของ agent: ทุก fact มีเวลาที่เป็นจริง (valid/invalid) และเวลาที่ระบบรับรู้ (created/expired) และใช้ LLM ยกเลิก fact เก่าที่ขัดกับของใหม่ · LongMemEval ดีกว่าการใส่บทสนทนาเต็ม 8.4–11.0 จุด ใช้ context ราว 1.6k แทน 115k token · ผู้เขียนเป็นบริษัทเจ้าของผลิตภัณฑ์"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph]
created: 2026-12-01
---

# Zep: A Temporal Knowledge Graph Architecture for Agent Memory

> อ่านจาก arXiv v1 (20 Jan 2025) `raw/pdf/rasmussen-2025-zep-graphiti-wp.pdf` 12 หน้า sha256 `d26f7eb59954…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ไม่พบฉบับตีพิมพ์ ตัวเลขอาจต่างจากฉบับตีพิมพ์ (ถ้ามี)
> · อ่านครบทุกหน้ารวมภาคผนวก prompt · เลขหน้าที่พิมพ์ = pdf page
> · **ต้นฉบับมีข้อความหาย:** ต้น section 2.2.1 ขาดตัว "E" และต้น section 2.2.2 (Facts) เริ่มกลางประโยค เปิดดูภาพหน้า 3 แล้ว ข้อความหายในตัว PDF เอง ไม่ได้เกิดจากการแปลง · prompt ดึง entity ใน 6.1.1 ถูกตัดท้ายหน้า 8
> · ไม่มี figure ใน paper

## สรุป 3 บรรทัด
- Graphiti เก็บ graph สามชั้น (episode ดิบ → entity และ fact → community) และเก็บเวลาสองแกนบนทุกเส้น คือช่วงที่ fact เป็นจริงในโลก และเวลาที่ระบบบันทึกหรือยกเลิก fact นั้น (p. 2–3)
- เมื่อมี fact ใหม่ที่ขัดกับของเดิม LLM จะตรวจและปิดช่วงเวลาของ fact เดิมแทนการลบ จึงเก็บประวัติของความสัมพันธ์ไว้ได้ (p. 3)
- บน LongMemEval (บทสนทนาเฉลี่ยราว 115,000 token) Zep ได้ 63.8% และ 71.2% เทียบกับการใส่บทสนทนาเต็ม 55.4% และ 60.2% ใช้ context เฉลี่ย 1.6k token และ latency ลดลงราว 90% (p. 7 Table 2)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ผู้เขียนมองว่า RAG ปัจจุบันออกแบบมาสำหรับคลังเอกสารที่แทบไม่เปลี่ยน ส่วน agent ต้องการหน่วยความจำที่รับข้อมูลใหม่จากบทสนทนาและข้อมูลธุรกิจตลอดเวลา | interpretation (ของผู้เขียน) | p. 1 |
| 2 | graph มีสามชั้น: episode (ข้อความดิบ เก็บแบบไม่สูญหาย) · entity และ fact ที่ดึงจาก episode · community ที่สรุปกลุ่ม entity · fact ย้อนกลับไปหา episode ต้นทางได้ | fact | p. 2–3 |
| 3 | bi-temporal: แกน T คือลำดับเวลาของเหตุการณ์ แกน T′ คือลำดับที่ระบบรับข้อมูล · ทุกเส้นเก็บ 4 เวลา: t′created, t′expired (ระบบบันทึก/ยกเลิก) และ t_valid, t_invalid (ช่วงที่ fact เป็นจริง) | fact | p. 2–3 |
| 4 | เวลาของ fact ดึงด้วย LLM จากข้อความโดยใช้เวลาที่ส่งข้อความ (t_ref) เป็นจุดอ้างอิง แปลงเวลาสัมพัทธ์ เช่น "สองสัปดาห์ก่อน" เป็นวันที่ | fact | p. 2–3, 10 (prompt 6.1.5) |
| 5 | การยกเลิก fact: LLM เทียบเส้นใหม่กับเส้นเดิมที่ความหมายใกล้กัน ถ้าขัดกันและช่วงเวลาซ้อนกัน ตั้ง t_invalid ของเส้นเดิมเป็น t_valid ของเส้นใหม่ และให้ข้อมูลที่รับเข้ามาทีหลัง (ตาม T′) ชนะเสมอ | fact | p. 3 |
| 6 | entity resolution: embed ชื่อ entity เป็นเวกเตอร์ 1024 มิติ ค้นด้วย cosine และ full-text แล้วให้ LLM ตัดสินว่าซ้ำหรือไม่ · fact dedup ค้นเฉพาะเส้นระหว่าง entity คู่เดียวกัน · เขียนลง graph ด้วย Cypher ที่กำหนดล่วงหน้า ไม่ให้ LLM เขียน query | fact | p. 3 |
| 7 | community ใช้ label propagation แทน Leiden เพราะขยายทีละ node ได้: node ใหม่เข้า community ที่เพื่อนบ้านส่วนใหญ่อยู่ · ผู้เขียนยอมรับว่านานไปจะเบี่ยงจากการรันใหม่ทั้งหมด ต้อง refresh เป็นระยะ | fact / interpretation (ของผู้เขียน) | p. 4 |
| 8 | การค้นมีสามวิธี: cosine, BM25 และ breadth-first search บน graph ตามด้วย reranker (RRF, MMR, episode-mentions, node distance, cross-encoder) · ผู้เขียนบอกว่าการค้นชื่อ community คล้ายการค้น key ระดับบนของ LightRAG | fact | p. 4–5 |
| 9 | ใช้ BGE-m3 ทั้ง embedding และ reranking · gpt-4o-mini-2024-07-18 สร้าง graph · gpt-4o-mini และ gpt-4o-2024-11-20 เป็นผู้ตอบ · ทดลองช่วง ธ.ค. 2024 – ม.ค. 2025 | fact | p. 5, 6 |
| 10 | DMR (500 บทสนทนา บทสนทนาละราว 60 ข้อความ): Zep 94.8% (gpt-4-turbo) เทียบ MemGPT 93.4% และบทสนทนาเต็ม 94.4% · gpt-4o-mini: Zep 98.2% เทียบบทสนทนาเต็ม 98.0% · ผู้เขียนเองบอกว่า DMR เล็กเกินไปและคำถามกำกวม | fact / interpretation (ของผู้เขียน) | p. 6 Table 1 |
| 11 | LongMemEval: gpt-4o-mini 55.4% → 63.8% · gpt-4o 60.2% → 71.2% · latency 31.3 → 3.20 วินาที และ 28.9 → 2.58 วินาที · context 115k → 1.6k token · ตัดสินด้วย GPT-4o โดยมีคำตอบอ้างอิง | fact | p. 7 Table 2 |
| 12 | ตัวเลข "ดีขึ้น 15.2% / 18.5%" เป็นการเปลี่ยนแปลงแบบสัมพัทธ์ ส่วนต่างจริงคือ 8.4 และ 11.0 จุด และคำนวณใหม่จาก Table 2 ได้ 15.16% และ 18.27% (ไม่ตรงกับ 18.5%) · ใน Table 3 ช่องที่ลดลงคิดเทียบกับค่าของ Zep ส่วนช่องที่เพิ่มคิดเทียบกับค่าของ baseline | interpretation (ของเรา) | p. 1, 7 Table 2–3 · คำนวณด้วยสคริปต์ด้านล่าง |
| 13 | แยกตามชนิดคำถาม: ดีขึ้นมากใน preference, temporal-reasoning และ multi-session แต่แย่ลงใน single-session-assistant ทั้งสองโมเดล (gpt-4o: 94.6% → 80.4%) และ knowledge-update แย่ลงเล็กน้อยกับ gpt-4o-mini (76.9% → 74.4%) | fact | p. 7–8 Table 3 |
| 14 | latency ของ Zep วัดผ่านเครือข่ายจากโน้ตบุ๊กใน Boston ไป AWS us-west-2 ส่วน baseline ไม่มี latency เครือข่าย · ทดสอบ MemGPT บน LongMemEval ไม่สำเร็จจึงไม่มีตัวเลขเทียบ | fact | p. 6–7 |
| 15 | สำหรับ backtest แกน T′ (เวลาที่ระบบรับรู้) ตรงกับสิ่งที่ point-in-time ต้องการมากกว่าแกน T เพราะ t_valid อาจย้อนไปก่อนวันที่เอกสารเผยแพร่ · แต่ T′ จะหมายถึงวันเผยแพร่ก็ต่อเมื่อป้อนเอกสารตามลำดับวันเผยแพร่ เพราะการยกเลิก fact ให้ของที่เข้าทีหลังชนะ (claim 5) และทั้งการดึง fact และเวลาใช้ LLM ซึ่งรู้อนาคตของช่วงทดสอบ | interpretation (ของเรา) | p. 3 |
| 16 | Table 3 แถว single-session-user ของสองโมเดลมีตัวเลขเหมือนกันทุกช่อง (81.4%, 92.9%, 14.1%) และ DMR ระบุว่าดึง 10 node/edge แต่ section 4 ระบุว่าดึง 20 ไม่แน่ใจว่าเป็นความผิดพลาดในการพิมพ์หรือไม่ | open question | p. 5, 6, 7 Table 3 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

claim 12 คำนวณด้วย `python -c "print((63.8/55.4-1)*100, (71.2/60.2-1)*100, (1-3.20/31.3)*100, (1-2.58/28.9)*100)"` ได้ 15.16, 18.27, 89.8, 91.1
และเทียบ delta ใน Table 3 ทุกแถวด้วยสคริปต์เดียวกัน: ช่องที่เพิ่ม = Zep/baseline − 1 ตรงกับที่พิมพ์ ช่องที่ลด = baseline/Zep − 1 (เช่น 94.6/80.4 − 1 = 17.66%) ถ้าคิดเทียบ baseline จะเป็น −15.0%

## วิธีการ (data, universe, period, signal)
- **ระบบ:** Zep (บริการเชิงพาณิชย์) และ Graphiti (graph engine) บน Neo4j (p. 2, 4)
- **ข้อมูล:** DMR 500 บทสนทนา บทสนทนาละ 5 session ไม่เกิน 12 ข้อความต่อ session (p. 6) · LongMemEval ชุดที่ paper เรียกว่า "LongMemEvals" บทสนทนาเฉลี่ยราว 115,000 token คำถาม 6 ชนิด (p. 5–6) · ไม่ใช่ข้อมูลการเงิน
- **เงื่อนไขที่เทียบ:** ใส่บทสนทนาเต็ม · สรุปบทสนทนา · MemGPT (ตัวเลขอ้างจาก paper ของ MemGPT) · Zep (p. 6–7)
- **การประเมิน:** มีคำตอบอ้างอิง LLM ตัดสินว่าคำตอบตรงหรือไม่ (DMR: ไม่ระบุรุ่น judge · LongMemEval: GPT-4o กับ prompt ของ benchmark) (p. 6–7) · ไม่มี significance test
- **ช่วงเวลา:** ทดลอง ธ.ค. 2024 – ม.ค. 2025 (p. 6)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] และ [[H-005]] ในโปรเจกต์ [[statarb-research]] ดูหน้า [[retrieval-augmented-generation]] และ [[look-ahead-bias]]
- **ส่วนที่ใช้ได้:** แนวคิดเก็บเวลาสองแกนบนทุกเส้นเป็นวิธีที่ตรงกับปัญหา point-in-time ของ graph (claim 3) ถ้าเก็บ graph 13F เป็นตารางเดียว ใส่วันสิ้นงวดเป็นแกน T และวันยื่นเป็นแกน T′ ก็สร้าง snapshot ณ วันใดก็ได้ด้วยการกรอง T′ ≤ วันนั้น แทนการเก็บ snapshot แยกทุกงวด (interpretation ของเรา)
- **ส่วนที่ใช้ไม่ได้ตรงๆ:** การดึง fact, เวลา และการยกเลิก fact ทำด้วย LLM ทั้งหมด (claim 4–6) จึงมีปัญหา look-ahead เหมือน GraphRAG และ LightRAG
- **label propagation แบบขยายทีละ node** (claim 7) ไม่จำเป็นสำหรับ H-005 ซึ่งสร้าง graph ใหม่ทุกไตรมาส การรันใหม่ทั้งหมดทุกงวดผลซ้ำได้ดีกว่า (interpretation ของเรา)
- **เชื่อมกับ [[chen-2024-m3-embedding]]:** Zep ใช้ BGE-m3 เป็น embedding และ reranker (p. 5) ซึ่งเป็นโมเดลจาก paper นั้น และค้นแบบ hybrid cosine + BM25 แบบเดียวกับที่ [[H-003]] พิจารณา

## Open questions
- ตัวเลขของ Zep มาจากบริษัทเจ้าของผลิตภัณฑ์ ยังไม่มีการทดสอบอิสระใน vault และไม่มี significance test
- การยกเลิก fact ด้วย LLM ผิดบ่อยแค่ไหน paper ไม่ได้วัด และ knowledge-update ซึ่งเป็นคำถามที่ตรงกับความสามารถนี้ที่สุดกลับแย่ลงกับ gpt-4o-mini (claim 13)
- ถ้าป้อนเอกสารย้อนหลังไม่ตามลำดับวันเผยแพร่ การยกเลิก fact จะให้ผลอย่างไร (claim 5, 15)
- งาน graph RAG ด้านการเงินใน `reading-list.md` ใช้เวลาแบบไหน (ยังไม่ได้ ingest)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]] · [[embeddings]]
- บทความ: [[rasmussen-2025-zep-graphiti-explained]]
- paper: [[edge-2024-graphrag]] · [[guo-2025-lightrag]] · [[chen-2024-m3-embedding]]
- hypothesis: [[H-004]] · [[H-005]]
