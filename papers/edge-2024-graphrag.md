---
type: paper
citekey: edge-2024-graphrag
title: "From Local to Global: A GraphRAG Approach to Query-Focused Summarization"
authors: ["Darren Edge", "Ha Trinh", "Newman Cheng", "Joshua Bradley", "Alex Chao", "Apurva Mody", "Steven Truitt", "Dasha Metropolitansky", "Robert Osazuwa Ness", "Jonathan Larson"]
year: 2024
journal: ""
doi: "10.48550/arXiv.2404.16130"
url: "https://arxiv.org/abs/2404.16130"
working_paper: "arXiv:2404.16130v2 (19 Feb 2025) · หน้าแรกระบุว่า Preprint. Under review."
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "GraphRAG ใช้ LLM สร้าง knowledge graph จากเอกสาร แบ่ง community ด้วย Leiden แล้วสรุปเป็นชั้นเพื่อตอบคำถามระดับทั้งคลังข้อความ · ชนะ vector RAG ด้าน comprehensiveness 72–83% · ใช้ LLM ทุกขั้นรวมถึงการตัดสินผล ไม่มีคำตอบอ้างอิง"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph]
created: 2026-12-01
---

# From Local to Global: A GraphRAG Approach to Query-Focused Summarization

> อ่านจากฉบับ arXiv v2 (19 Feb 2025) `raw/pdf/edge-2024-graphrag-wp.pdf` 26 หน้า sha256 `730f1a9f38d1…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** หน้าแรกระบุว่า "Preprint. Under review." ตัวเลขอาจต่างจากฉบับตีพิมพ์ (ถ้ามี)
> · เลขหน้าที่พิมพ์ = pdf page · อ่านเนื้อหาหลัก p. 1–12 ครบ · ภาคผนวก (prompt, ตัวอย่าง, สถิติ) ไม่ได้อ่านละเอียด
> · ตัวเลข win rate คัดจากเนื้อความ p. 9–10 ไม่ได้อ่านจาก heatmap ใน Figure 2

## สรุป 3 บรรทัด
- vector RAG (ดึงข้อความที่ใกล้ query ด้วย embedding) ตอบคำถามที่ต้องเข้าใจทั้งคลังข้อความไม่ได้ GraphRAG จึงให้ LLM สร้าง knowledge graph จากเอกสาร แบ่ง community แล้วสรุปไว้ล่วงหน้า (p. 1–2)
- บนคลังข้อความราว 1 ล้าน token สองชุด GraphRAG ชนะ vector RAG ด้าน comprehensiveness 72–83% และ diversity 62–82% ตามการตัดสินของ LLM (p. 9)
- สรุปจาก community ชั้นบนสุดใช้ token น้อยกว่าการสรุปข้อความต้นฉบับทั้งหมดเกิน 97% โดยยังชนะ vector RAG (p. 10)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ผู้เขียนเรียก RAG ที่ดึงข้อความใกล้ query ด้วย embedding ว่า vector RAG และบอกว่าใช้ได้กับคำถามที่คำตอบอยู่ในข้อความไม่กี่ชิ้น แต่ใช้ไม่ได้กับคำถามที่ต้องเข้าใจทั้งคลัง (sensemaking) | interpretation (ของผู้เขียน) | p. 1–2 |
| 2 | ขั้น indexing: แบ่งเอกสารเป็น chunk → LLM ดึง entity, relationship และ claim → รวมเป็น graph โดยจำนวนครั้งที่ความสัมพันธ์ซ้ำกันเป็นน้ำหนักของเส้น → แบ่ง community แบบลำดับชั้นด้วย Leiden → LLM สรุปแต่ละ community | fact | p. 4–6 Figure 1 |
| 3 | ผู้เขียนระบุว่าการให้ LLM ดึง relationship และ claim เป็นการสรุปแบบ abstractive ที่อาจได้ความสัมพันธ์ซึ่งไม่ได้เขียนไว้ตรงๆ ในข้อความ | fact | p. 5 |
| 4 | ขั้นตอบคำถาม: ใช้สรุปของ community ระดับที่เลือก สร้างคำตอบย่อยพร้อมคะแนน 0–100 แบบขนาน (map) แล้วรวมคำตอบที่คะแนนสูงเป็นคำตอบสุดท้าย (reduce) | fact | p. 6 |
| 5 | การจับคู่ entity ใช้ string ที่ตรงกันทุกตัวอักษร | fact | p. 5 |
| 6 | ข้อมูล: transcript podcast 1669 chunk (~1 ล้าน token) และข่าว ก.ย. 2013 – ธ.ค. 2023 3197 chunk (~1.7 ล้าน token) chunk ละ 600 token ซ้อน 100 · graph ได้ 8,564 node 20,691 edge (podcast) และ 15,754 node 19,520 edge (ข่าว) | fact | p. 8–9 |
| 7 | การประเมิน: LLM สร้าง persona ผู้ใช้ งาน และคำถาม 125 ข้อต่อชุดข้อมูล แล้วให้ LLM อีกตัวตัดสินคำตอบสองระบบแบบตัวต่อตัวตามเกณฑ์ comprehensiveness, diversity, empowerment และ directness (เกณฑ์ควบคุม) | fact | p. 6–8 |
| 8 | GraphRAG และการสรุปแบบ global ชนะ vector RAG ด้าน comprehensiveness 72–83% (podcast) และ 72–80% (ข่าว) ด้าน diversity 75–82% และ 62–71% · vector RAG ได้คำตอบตรงประเด็น (directness) ที่สุด | fact | p. 9 |
| 9 | สรุปจาก community ชั้นบนสุด (C0) ใช้ token น้อยกว่าการสรุปข้อความต้นฉบับเกิน 97% (9–43 เท่า) และยังชนะ vector RAG ที่ 72% (comprehensiveness) และ 62% (diversity) | fact | p. 10 Table 2 |
| 10 | การทดลองที่ 2 นับ claim ในคำตอบ: ทุกวิธีแบบ global ได้ claim มากกว่า vector RAG อย่างมีนัยสำคัญทางสถิติ (p<.05) · การตัดสินของ LLM ตรงกับการนับ claim 78% (comprehensiveness) และ 69–70% (diversity) | fact | p. 9, 11 Table 3 |
| 11 | ผู้เขียนยอมรับว่าประเมินบนคลังข้อความแค่สองชุด และยังไม่ได้วัดอัตราการแต่งข้อมูล (fabrication) | interpretation (ของผู้เขียน) | p. 11 |
| 12 | ระบบใช้ gpt-4-turbo ผ่าน API · การสร้าง index ของ podcast ใช้เวลา 281 นาที | fact | p. 9 |
| 13 | GraphRAG ทำมาเพื่อตอบคำถามระดับทั้งคลังข้อความ ไม่ได้ให้คะแนนความคล้ายระหว่าง entity สองตัว ส่วนที่อาจใช้กับการเลือกคู่หุ้นคือ graph และ community ที่ได้ตอน indexing ไม่ใช่ส่วนตอบคำถาม | interpretation (ของเรา) | p. 4–6 |
| 14 | ถ้าใช้กับ backtest: graph มาจาก LLM ซึ่งอาจเติมความสัมพันธ์ที่ไม่มีในเอกสาร (claim 3) และรู้อนาคตของช่วงที่ทดสอบ ตามกติกาข้อ 5 ของ pack quant · ส่วนการประเมินด้วย LLM ตัดสินโดยไม่มีคำตอบอ้างอิงใช้แทนการวัดผลตอบแทนไม่ได้ | interpretation (ของเรา) | p. 5, 6–8 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** transcript podcast *Behind the Tech* และชุดข่าว ก.ย. 2013 – ธ.ค. 2023 (p. 8)
- **เงื่อนไขที่เทียบ:** GraphRAG สี่ระดับ community (C0–C3) · การสรุปข้อความต้นฉบับแบบ map-reduce (TS) · vector RAG (SS) · ทุกเงื่อนไขใช้ context window และ prompt เดียวกัน ต่างกันแค่สิ่งที่ใส่ลงใน context (p. 8)
- **การตั้งค่า:** context window 8k token · LLM คือ gpt-4-turbo · Leiden จากไลบรารี graspologic (p. 9)
- **การประเมิน:** LLM-as-a-judge แบบตัวต่อตัวหลายรอบ และการนับ claim ด้วย Claimify (p. 7–9)
- ไม่ใช่งานการเงิน ไม่มีราคาหรือผลตอบแทน

## ใช้กับงานเราอย่างไร
- เป็นที่มาของ [[H-004]] ในโปรเจกต์ [[statarb-research]] และเป็น paper แรกใน vault เรื่อง RAG ดูหน้า [[retrieval-augmented-generation]]
- ส่วนที่ใช้ได้กับการเลือกคู่: graph ของ entity ที่มีน้ำหนักเส้น และการแบ่ง community ด้วย Leiden หุ้นใน community เดียวกันอาจเป็นคู่ที่ควรตรวจ (interpretation ของเรา)
- ต่างจากงานเรา:
  - **ที่มาของ graph:** paper ให้ LLM อ่านข้อความแล้วสร้าง graph ส่วน 13F มี graph ผู้ยื่น–หุ้นอยู่แล้วโดยไม่ต้องใช้ LLM
  - **การวัดผล:** paper ใช้ LLM ตัดสินคุณภาพคำตอบ ส่วนงานเราต้องวัดด้วยผลตอบแทน out-of-sample ตามโปรโตคอล v1
  - **look-ahead:** ข้อมูลข่าวในงานนี้ครอบคลุมถึงปี 2023 และ LLM ที่ใช้รู้ข้อมูลช่วงนั้นอยู่แล้ว ซึ่งไม่เป็นปัญหาสำหรับงานถามตอบ แต่เป็นปัญหาสำหรับ backtest

## Open questions
- ถ้าสร้าง graph จาก 13F โดยตรง (ไม่ใช้ LLM) แล้วใช้แค่ community detection แบบ Leiden ยังนับว่าเป็น "GraphRAG" หรือเป็นวิธี graph ทั่วไป ควรตั้งชื่อใน H-004 ให้ตรง
- paper ที่ใช้ graph RAG กับข้อมูลการเงิน (6 ชิ้นใน `reading-list.md`) จัดการเรื่อง look-ahead อย่างไร
- ภาคผนวก G (สถิติเต็ม) และ prompt ยังไม่ได้อ่าน

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[edge-2024-graphrag-explained]]
- hypothesis: [[H-004]]
