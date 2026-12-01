---
type: paper
citekey: guo-2025-lightrag
title: "LightRAG: Simple and Fast Retrieval-Augmented Generation"
authors: ["Zirui Guo", "Lianghao Xia", "Yanhua Yu", "Tu Ao", "Chao Huang"]
year: 2025
journal: "Findings of the Association for Computational Linguistics: EMNLP 2025"
pages: "10746–10761"
doi: "10.18653/v1/2025.findings-emnlp.568"
url: "https://aclanthology.org/2025.findings-emnlp.568.pdf"
working_paper: "arXiv:2410.05779 (ไม่ได้ใช้ อ่านจากฉบับตีพิมพ์)"
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "LightRAG สร้าง knowledge graph ด้วย LLM แบบไม่มี community แล้วค้นด้วย keyword สองระดับผ่าน vector DB · ชนะ RAG แบบ chunk 54–88% แต่ชนะ GraphRAG แค่ราว 50–55% ยกเว้นด้าน diversity · ถูกกว่า GraphRAG มากตอนค้นและตอนเพิ่มข้อมูล · ประเมินด้วย LLM ตัดสินไม่มีคำตอบอ้างอิง"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph]
created: 2026-12-01
---

# LightRAG: Simple and Fast Retrieval-Augmented Generation

> อ่านจากฉบับตีพิมพ์ใน Findings of EMNLP 2025 (ACL Anthology) `raw/pdf/guo-2025-lightrag.pdf` 16 หน้า sha256 `cdd04718353c…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: fulltext** เลขหน้าเป็นของ proceedings (pp. 10746–10761) · อ่านครบทั้งเนื้อหาหลักและภาคผนวก
> · ภาพ prompt (Figure 2–6) ใน PDF เป็นภาพ ไม่มีชั้นข้อความ จึงไม่ได้อ่านเนื้อ prompt
> · ตัวเลขใน Table 1 ดึงจากข้อความด้วยสคริปต์ และตรวจว่าทุกคู่รวมได้ 100% (คำสั่งอยู่ใต้ claim table)

## สรุป 3 บรรทัด
- LightRAG ให้ LLM ดึง entity และ relationship จากเอกสารเป็น graph เหมือน GraphRAG แต่ไม่แบ่ง community · ตอนถามให้ LLM แยก keyword ระดับรายละเอียดกับระดับธีม แล้วค้น entity และ relation ผ่าน vector database (p. 10748–10749)
- บน 4 ชุดข้อมูลจากหนังสือเรียน (0.6–5.1 ล้าน token) LLM ตัดสินว่า LightRAG ชนะ RAG แบบ chunk 54.0–88.4% แต่ชนะ GraphRAG ด้าน overall เพียง 49.6–54.8% และชนะชัดเฉพาะ diversity 59.2–77.2% (p. 10751 Table 1)
- ต้นทุนตอนค้นบนชุด Legal: GraphRAG ใช้ราว 610,000 token และหลายร้อย API call ต่อคำถาม LightRAG ใช้ไม่ถึง 100 token และ 1 call · เพิ่มเอกสารใหม่ได้โดยไม่ต้องสร้าง index ใหม่ (p. 10752–10753 Table 3)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ผู้เขียนบอกว่า RAG ที่มีอยู่เก็บข้อมูลแบบแบน (chunk แยกกัน) จึงตอบคำถามที่ต้องเชื่อมหลายเรื่องเข้าด้วยกันได้ไม่ดี คำตอบออกมาเป็นท่อนๆ | interpretation (ของผู้เขียน) | p. 10746 |
| 2 | ขั้น indexing มีสามขั้นที่ใช้ LLM ทั้งหมด: ดึง entity กับ relationship จากแต่ละ chunk → profiling สร้างคู่ key-value (entity ใช้ชื่อเป็น key เดียว relation มีได้หลาย key รวมธีมจาก entity ที่เชื่อม) → รวม entity และ relation ที่เหมือนกันจากต่าง chunk | fact | p. 10748 |
| 3 | การเพิ่มเอกสารใหม่: index เอกสารใหม่ด้วยขั้นตอนเดิม แล้วรวม graph ด้วยการ union เซตของ node และเซตของ edge ไม่ต้องสร้าง index ทั้งหมดใหม่ | fact | p. 10748–10749 |
| 4 | การค้นแบบสองระดับ: LLM แยก keyword ระดับล่าง (entity เฉพาะ) และระดับบน (ธีมกว้าง) จาก query → vector database จับคู่ keyword ระดับล่างกับ entity และระดับบนกับ relation → เพิ่ม node เพื่อนบ้านหนึ่งขั้นของสิ่งที่ค้นได้ | fact | p. 10749 |
| 5 | context ที่ส่งให้ LLM ตอบคือชื่อและคำอธิบายของ entity และ relation ที่ค้นได้ บวกข้อความต้นฉบับบางส่วน | fact | p. 10750 |
| 6 | ข้อมูล: 4 ชุดจาก UltraDomain (หนังสือเรียนระดับวิทยาลัย 428 เล่ม) คือ Agriculture 12 เอกสาร 2,017,886 token · CS 10 / 2,306,535 · Legal 94 / 5,081,069 · Mix 61 / 619,009 · คำถาม 125 ข้อต่อชุด สร้างด้วย LLM ตามวิธีของ Edge et al. (5 ผู้ใช้ × 5 งาน × 5 คำถาม) | fact | p. 10750, 10755 Table 4 |
| 7 | การประเมิน: ไม่มีคำตอบอ้างอิง ใช้ GPT-4o-mini ตัดสินคำตอบสองระบบแบบตัวต่อตัวใน 4 มิติ (comprehensiveness, diversity, empowerment, overall) โดยสลับตำแหน่งคำตอบเพื่อลด position bias · GPT-4o-mini เป็น LLM ที่ LightRAG ใช้ในทุกขั้นด้วย · chunk 1200 · gleaning = 1 ทั้ง LightRAG และ GraphRAG | fact | p. 10756 |
| 8 | เทียบกับ RAG แบบ chunk (NaiveRAG, RQ-RAG, HyDE) LightRAG ชนะ 54.0–88.4% ทุกช่อง · ช่องว่างกว้างสุดในชุด Legal ซึ่งใหญ่สุด baseline ได้แค่ 11.6–26.8% | fact | p. 10750–10751 Table 1 |
| 9 | เทียบกับ GraphRAG: LightRAG ชนะ overall 52.0–54.8% ใน Agriculture, CS, Legal และแพ้เล็กน้อยใน Mix (49.6%) · comprehensiveness 49.6–54.4% · ชนะชัดเฉพาะ diversity 59.2–77.2% | fact | p. 10751 Table 1 |
| 10 | ผู้เขียนสรุปว่า LightRAG "เหนือกว่า GraphRAG อย่างสม่ำเสมอ" · paper ไม่รายงาน significance test หรือช่วงความเชื่อมั่น · ถ้าประมาณแบบ binomial ที่ 250 การตัดสิน ช่วง 95% รอบ 50% กว้างราว ±6.2 จุด (ที่ 125 ราว ±8.8) ส่วนต่าง overall และ comprehensiveness กับ GraphRAG อยู่ในช่วงนี้ | interpretation (ของผู้เขียน) / interpretation (ของเรา) | p. 10751 · คำนวณด้วยสคริปต์ด้านล่าง |
| 11 | Ablation: ตัดการค้นระดับบน (-High) ผลลดลงเกือบทุกช่อง · ตัดข้อความต้นฉบับออกจาก context (-Origin) ผลไม่ลดชัดเจน และดีขึ้นในบางชุด (Agriculture, Mix) ผู้เขียนตีความว่าข้อมูลที่ดึงเข้า graph เพียงพอและข้อความต้นฉบับมี noise | fact / interpretation (ของผู้เขียน) | p. 10751–10752 Table 2 |
| 12 | ต้นทุนบน Legal: GraphRAG มี 1,399 community ใช้ 610 community ระดับ 2 ตอนค้น ราว 1,000 token ต่อรายงาน รวม 610,000 token และหลายร้อย call · LightRAG ใช้ไม่ถึง 100 token กับ 1 call สำหรับสร้าง keyword · ตอนเพิ่มข้อมูลขนาดเท่า Legal GraphRAG ต้องสร้างรายงาน community ใหม่ราว 1,399 × 2 × 5,000 token | fact | p. 10752–10753 Table 3 |
| 13 | ตัวเลข "ไม่ถึง 100 token" ของ LightRAG นับเฉพาะการสร้าง keyword ไม่ได้นับ context ของ entity, relation และข้อความที่ส่งเข้า LLM ตอนตอบ ตาราง 3 จึงไม่ใช่การเทียบต้นทุนต่อคำถามทั้งหมด | interpretation (ของเรา) | p. 10750, 10752 |
| 14 | เพิ่มเอกสาร 5 ชิ้น (41,224–73,989 token): LightRAG ใช้ 418–561 วินาทีต่อชิ้น GraphRAG 642–953 วินาที · เวลาตอบเฉลี่ย 11.2 vs 23.6 วินาที · พื้นที่เก็บ 39.5 MB vs 286.7 MB · paper ไม่ระบุว่าเพิ่มเข้าไปใน index ของชุดข้อมูลไหน | fact | p. 10756 Table 5–7 |
| 15 | ผู้เขียนระบุว่าการรองรับเวลา (time-awareness) และข้อมูลหลายรูปแบบเป็นทิศทางในอนาคต · การ union graph (claim 3) ไม่เก็บว่าความสัมพันธ์ถูกเพิ่มเมื่อไร ถ้าใช้กับ backtest ต้องเก็บ snapshot ของ graph ณ แต่ละวันเอง และ LLM ที่สร้าง graph รู้อนาคตของช่วงทดสอบตามกติกาข้อ 5 ของ pack quant | interpretation (ของผู้เขียน) / interpretation (ของเรา) | p. 10748–10749, 10754 |
| 16 | case study ใน Table 9 มีคำถามเรื่องการ normalize feature แต่คำตอบทั้งสองระบบพูดถึงตัวชี้วัดของระบบแนะนำหนัง ซึ่งตรงกับคำถามตัวอย่างใน 9.3 · และข้อความ p. 10748 อ้างว่า prompt สร้าง graph อยู่ใน 9.4.2 แต่ 9.4.2 คือ prompt สร้างคำถาม (prompt สร้าง graph อยู่ 9.4.1) | open question | p. 10748, 10756–10757, 10761 Table 9 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า = pdf page + 10745 (pdf page 1 = p. 10746)

ตัวเลข claim 8–10 ดึงจาก Table 1 ด้วยสคริปต์ Python อ่านไฟล์ `raw/pdf/guo-2025-lightrag.txt` (pdf page 6) แยกค่าเป็นคู่ baseline/LightRAG ตรวจว่าทุกคู่รวม 100% แล้วหาค่าต่ำสุดและสูงสุด
ช่วงความเชื่อมั่นใน claim 10 คำนวณด้วย `python -c "import math;[print(n,round(1.96*math.sqrt(0.25/n)*100,1)) for n in (125,250)]"` (ประมาณแบบ binomial ที่ p = 0.5 สมมติว่าการตัดสินเป็นอิสระต่อกัน ซึ่งไม่จริงเพราะคำถามเดียวกันถูกตัดสินสองลำดับ ช่วงจริงจึงน่าจะกว้างกว่านี้)
ค่าทุกช่องใน Table 1 เป็นผลคูณของ 0.4% ตรงกับ 250 การตัดสิน (125 คำถาม × 2 ลำดับ) แต่ paper ไม่ได้เขียนจำนวนนี้ตรงๆ

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** UltraDomain 4 ชุด (Agriculture, CS, Legal, Mix) จากหนังสือเรียน ไม่มีมิติเวลา ไม่ใช่ข้อมูลการเงิน (ชุด Legal เน้นกฎหมายบริษัท การปรับโครงสร้าง และการกำกับดูแล) (p. 10755)
- **เงื่อนไขที่เทียบ:** NaiveRAG · RQ-RAG (แตก query เป็นคำถามย่อย) · HyDE (ให้ LLM เขียนเอกสารสมมติแล้วใช้ค้น) · GraphRAG (p. 10755) · ablation -High, -Low, -Origin (p. 10751–10752)
- **การตั้งค่า:** GPT-4o-mini ทุกขั้น · nano vector database · chunk 1200 · gleaning 1 (p. 10755–10756) · paper ไม่ระบุ embedding model และไม่ระบุว่า GraphRAG ใช้ LLM ตัวไหน
- **การประเมิน:** LLM-as-a-judge แบบตัวต่อตัว สลับตำแหน่งคำตอบ ไม่มี significance test (p. 10756)
- **ต้นทุน:** วิเคราะห์ token และ API call บน Legal (Table 3) และวัดเวลา/พื้นที่จริงใน Table 5–7 (p. 10752–10753, 10756)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ในฐานะทางเลือกที่เบากว่า [[edge-2024-graphrag]] ดูหน้า [[retrieval-augmented-generation]]
- ส่วนที่อาจใช้ได้: graph entity–relation ที่เพิ่มข้อมูลทีละงวดได้โดยไม่ต้องสร้างใหม่ (claim 3) เข้ากับข้อมูลที่มาเป็นไตรมาสอย่าง 13F หรือ 10-K (interpretation ของเรา)
- ต่างจากงานเรา:
  - **ไม่มี community:** LightRAG ตัดขั้น Leiden ออก ซึ่งเป็นส่วนเดียวของ GraphRAG ที่ [[H-004]] คิดว่าอาจใช้จับกลุ่มหุ้นได้ ถ้าจะใช้ LightRAG ต้องนิยามความคล้ายของคู่จาก graph เอง เช่น เพื่อนบ้านร่วม
  - **ไม่มีเวลา:** union graph ไม่เก็บวันที่ จึงสร้าง graph ณ วันใดวันหนึ่งย้อนหลังไม่ได้ถ้าไม่ได้เก็บ snapshot (claim 15)
  - **การวัดผล:** LLM ตัดสินคุณภาพคำตอบ ส่วนงานเราวัดด้วยผลตอบแทน out-of-sample ตามโปรโตคอล v1

## Open questions
- ผลที่ชนะ GraphRAG มาจากวิธีจริงหรือจาก noise: ไม่มี significance test และส่วนต่าง overall อยู่ในช่วงที่ binomial อธิบายได้ (claim 10) ต้องรอการเทียบอิสระ
- LLM ตัวเดียวกัน (GPT-4o-mini) ทั้งสร้างคำตอบและตัดสิน ถ้า GraphRAG ใช้ LLM คนละตัว judge อาจเอนเข้าหาคำตอบที่เขียนสไตล์เดียวกับตัวเอง paper ไม่ได้ระบุ
- [[han-2026-rag-vs-graphrag]] ไม่ได้รวม LightRAG ในการเทียบ จึงยังไม่มีผลของ LightRAG บนชุดข้อมูลที่มีคำตอบอ้างอิงใน vault
- Zep/Graphiti (ใน `reading-list.md`) เพิ่มมิติเวลาให้ graph ซึ่งเป็นสิ่งที่ LightRAG บอกว่ายังไม่มี ควร ingest ก่อนตัดสินวิธีของ H-004

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[guo-2025-lightrag-explained]]
- paper: [[edge-2024-graphrag]] (baseline หลัก) · [[han-2026-rag-vs-graphrag]]
- hypothesis: [[H-004]]
