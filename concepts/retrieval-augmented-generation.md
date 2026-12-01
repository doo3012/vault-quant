---
type: concept
title: "Retrieval-Augmented Generation (RAG และ GraphRAG)"
summary: "ให้ LLM ตอบคำถามจากเอกสารภายนอกโดยดึงข้อความที่เกี่ยวข้องมาใส่ context · vector RAG ดีกับคำถามขั้นเดียวเชิงรายละเอียด · GraphRAG ดีกับคำถามหลายขั้นหรือระดับทั้งคลังแต่แพงกว่า · ไม่มีฝ่ายชนะตลอด และการให้ LLM ตัดสินมี position bias"
aliases: ["RAG", "vector RAG", "GraphRAG", "Graph RAG", "knowledge graph", "query-focused summarization"]
model: "claude-opus-5-5"
tags: [concept]
created: 2026-12-01
---

# Retrieval-Augmented Generation (RAG และ GraphRAG)

## นิยาม
ระบบที่ใช้ query ของผู้ใช้ดึงข้อมูลจากแหล่งภายนอก แล้วใส่ข้อมูลนั้นลงใน prompt ให้ LLM สร้างคำตอบ เหมาะเมื่อข้อมูลทั้งหมดใหญ่เกิน context window ของ LLM
([[edge-2024-graphrag]] p. 2)

## ทำไมสำคัญ
เป็นหัวข้อที่ผู้ใช้ต้องการศึกษาก่อน pre-register [[H-004]] และการเลือกระหว่าง embedding แบบ dense, sparse หรือ graph เป็นแกนของการค้นในระบบเหล่านี้ (ดู [[embeddings]])

## สิ่งที่เรารู้ตอนนี้
- **vector RAG** ดึงข้อความที่ใกล้ query ในพื้นที่ embedding ตอบคำถามที่คำตอบอยู่ในข้อความไม่กี่ชิ้นได้ดี แต่ตอบคำถามที่ต้องเข้าใจทั้งคลัง เช่น "ธีมหลักของข้อมูลชุดนี้คืออะไร" ไม่ได้
  ([[edge-2024-graphrag]] p. 1–2 interpretation ผู้เขียน)
- **GraphRAG** ให้ LLM ดึง entity, relationship และ claim จากเอกสารมาสร้าง graph แบ่ง community แบบลำดับชั้นด้วย Leiden แล้วสรุปแต่ละ community ไว้ล่วงหน้า
  ตอนถามจึงสรุปจาก community แทนการดึงข้อความ ([[edge-2024-graphrag]] p. 4–6)
- บนคลังข้อความราว 1 ล้าน token สองชุด GraphRAG ชนะ vector RAG ด้าน comprehensiveness และ diversity ตามการตัดสินของ LLM ส่วน vector RAG ให้คำตอบตรงประเด็นกว่า
  ([[edge-2024-graphrag]] p. 9)
- ข้อจำกัด: graph มาจากการสรุปของ LLM ซึ่งอาจเติมความสัมพันธ์ที่ไม่ได้เขียนไว้ (p. 5) · การประเมินไม่มีคำตอบอ้างอิง ใช้ LLM ตัดสิน และยังไม่ได้วัดอัตราการแต่งข้อมูล
  ([[edge-2024-graphrag]] p. 5, 6–8, 11)
- ขั้นการค้นใน vector RAG คือปัญหาเดียวกับที่ [[luan-2021-sparse-dense]], [[thakur-2021-beir]] และ [[chen-2024-m3-embedding]] ศึกษา ซึ่งพบว่า sparse, dense และ hybrid เหมาะกับงานต่างกัน (interpretation เรา)
- เมื่อคุมเงื่อนไขให้เท่ากัน RAG กับ GraphRAG เสริมกัน ไม่มีฝ่ายชนะตลอด: RAG ดีกว่าในคำถามขั้นเดียวที่ต้องการรายละเอียด (NQ F1 64.78 สูงสุด)
  GraphRAG แบบ HippoRAG2 และ community Local ดีกว่าในคำถามหลายขั้น ([[han-2026-rag-vs-graphrag]] p. 4 Table 1–2)
- graph ที่ LLM สร้างไม่ครบ (ราว 65% ของ entity ที่เป็นคำตอบอยู่ใน graph) และคุณภาพขึ้นกับรุ่นของ LLM ที่ใช้สร้าง ([[han-2026-rag-vs-graphrag]] p. 4, 6, 11)
- GraphRAG มีต้นทุนสูงกว่าตอนสร้าง index มาก (MultiHop-RAG: 5,560–7,702 วินาที เทียบกับ 135 ของ RAG) ([[han-2026-rag-vs-graphrag]] p. 6 Table 4)
- การผสมสองวิธี (เลือกตามชนิดคำถาม หรือรวม context) ช่วยในงาน QA แต่ไม่ช่วยใน summarization ([[han-2026-rag-vs-graphrag]] p. 5–7)
- การให้ LLM ตัดสินผลมี position bias: สลับลำดับคำตอบแล้วผลเปลี่ยนหรือกลับข้าง ควรประเมินทั้งสองลำดับและเฉลี่ย ([[han-2026-rag-vs-graphrag]] p. 7, 12)
- **LightRAG** สร้าง graph ด้วย LLM เหมือน GraphRAG แต่ไม่แบ่ง community · ตอนถามให้ LLM แยก keyword ระดับรายละเอียดกับระดับธีม แล้วค้น entity และ relation ผ่าน vector database พร้อมเพื่อนบ้านหนึ่งขั้น
  และเพิ่มเอกสารใหม่ด้วยการ union graph ไม่ต้องสร้างใหม่ ([[guo-2025-lightrag]] p. 10748–10749)
- บน 4 ชุดข้อมูลจากหนังสือเรียน LightRAG ชนะ RAG แบบ chunk 54.0–88.4% แต่เทียบกับ GraphRAG ได้ overall 49.6–54.8% และชนะชัดเฉพาะ diversity 59.2–77.2% ตามการตัดสินของ GPT-4o-mini ที่สลับลำดับคำตอบ
  ([[guo-2025-lightrag]] p. 10751 Table 1, p. 10756) ผู้เขียนสรุปว่าเหนือกว่า GraphRAG อย่างสม่ำเสมอ แต่ไม่มี significance test และส่วนต่างอยู่ใกล้ 50% (interpretation เรา)
- ต้นทุนตอนค้นและตอนเพิ่มข้อมูลของ LightRAG ต่ำกว่า GraphRAG มาก (Legal: ไม่ถึง 100 token และ 1 call สำหรับสร้าง keyword เทียบกับราว 610,000 token ของรายงาน community · เวลาตอบเฉลี่ย 11.2 vs 23.6 วินาที)
  ([[guo-2025-lightrag]] p. 10752 Table 3, p. 10756 Table 6) ตัวเลข token ของ LightRAG ไม่รวม context ตอนตอบ (interpretation เรา)
- graph แบบ LightRAG ยังไม่มีมิติเวลา ผู้เขียนระบุว่าเป็นงานในอนาคต ([[guo-2025-lightrag]] p. 10754)
- **Zep/Graphiti** เพิ่มมิติเวลาให้ graph: เก็บ episode ดิบ, entity/fact และ community เป็นสามชั้น ทุก fact มีเวลาสองแกน (ช่วงที่เป็นจริง และเวลาที่ระบบบันทึก/ยกเลิก)
  และใช้ LLM ปิดช่วงเวลาของ fact เดิมที่ขัดกับของใหม่แทนการลบ ([[rasmussen-2025-zep-graphiti]] p. 2–3) · community ใช้ label propagation ที่ขยายทีละ node แทน Leiden (p. 4)
- บนหน่วยความจำบทสนทนายาว (LongMemEval ~115k token มีคำตอบอ้างอิง) Zep ดีกว่าการใส่บทสนทนาเต็ม 8.4–11.0 จุด ด้วย context เฉลี่ย 1.6k token แต่แย่ลงในคำถามบางชนิด
  ([[rasmussen-2025-zep-graphiti]] p. 7 Table 2–3) · ตัวเลขมาจากบริษัทเจ้าของผลิตภัณฑ์ และ "ดีขึ้น 18.5%" ใน abstract เป็นค่าสัมพัทธ์ (interpretation เรา)
- **ใช้กับข่าวหุ้น:** Graph-RAG สองขั้น (ค้นข่าวด้วยเวกเตอร์ แล้วขยายไปหุ้นเพื่อนบ้านตามเส้นที่ถ่วงด้วย sentiment จาก FinBERT) บนหุ้น 10 ตัว ได้ entity recall ดีขึ้น 0.860 → 0.924 (p < 0.001)
  แต่ semantic similarity กับคำตอบอ้างอิงเท่าเดิม และแพ้ในคำถามข้อเท็จจริงของหุ้นตัวเดียว ([[bastakoti-2026-graph-rag-sentiment]] p. 4–5 Table I) · คำตอบอ้างอิงสร้างด้วย LLM ตัวเดียวกับผู้ตอบ และไม่มีการทดสอบกับราคา (p. 5)
- **ใช้กับ filing ของบริษัท:** บน FinanceBench การให้ LLM แปลง chunk เป็นประโยค fact ก่อนตอบ เพิ่ม faithfulness 0.016–0.093 (มากในโมเดลเล็ก) และส่ง token เข้าโมเดลตอบน้อยลงมาก
  ([[barry-2025-graphrag-finance]] pdf p. 7 Table 1, Figure 4) · แต่ตัววัดดูแค่ความสอดคล้องกับ context ไม่ได้ดูความถูกต้อง และ schema ของ KG-RAG สร้างจากคำถามทดสอบ (pdf p. 5–6)
- ตัววัด faithfulness และ hallucination แบบ LLM-as-a-judge (RAGAS, DeepEval) เทียบคำตอบกับ context ที่ระบบดึงมาเอง ระบบที่ดึง context ผิดแต่ตอบตามนั้นก็ได้คะแนนสูงได้ (interpretation เรา จาก [[barry-2025-graphrag-finance]] pdf p. 6 และ [[bastakoti-2026-graph-rag-sentiment]] p. 4)
- **graph จากข้อมูลโครงสร้าง + LLM เขียน query:** graph หุ้นเกาหลี 2,879 บริษัทสร้างจาก API (ราคา, PER/PBR, งบ, sector) และรายชื่อคู่แข่งจากรายงานนักวิเคราะห์ ไม่ใช้ LLM สร้าง graph แต่ใช้ GPT-4.1 แปลงคำถามเป็น Cypher
  ([[lee-2026-stock-kg-reasoning]] pdf p. 2–3) · มีแค่ case study สองกรณี ไม่มีการวัดผล และ Cypher ที่แสดงไม่ตรงกับคำบรรยาย (pdf p. 3–6)
- **graph RAG เป็นสัญญาณเทรด:** FinKario ให้ LLM สร้าง graph จากบทวิเคราะห์หุ้นจีน แล้วให้ LLM ทำนายขึ้น/ลงรายสัปดาห์ · backtest long-only ราว 6 เดือน (ส.ค. 2024 – มี.ค. 2025) ACC 0.581 เทียบ baseline ที่ดีที่สุด 0.575
  ([[li-2025-finkario]] pdf p. 6–8 Table 2) · ไม่มีค่าธรรมเนียม ไม่มี significance test ผลกระจุกช่วง ก.พ. 2025 และ LLM ทำนายข้อมูลในอดีต (pdf p. 4, 6–9) จึงยังไม่ใช่หลักฐานว่าใช้เทรดได้ (interpretation เรา)
  · ใน ablation ของ paper เดียวกัน การค้นแบบ LightRAG บน graph เดียวกันได้ผลต่ำกว่า FinKario-RAG แต่ดีกว่า RAG ธรรมดา (pdf p. 8 Table 4)
- **triplet ที่ผิดทำให้ตัวตรวจพลาด:** บน 10-K ของ S&P 100 (755 ตัวอย่าง) เมื่อใส่ triplet ที่ LLM ดึงโดยไม่ตรวจ MCC ของตัวตรวจ hallucination แบบ LLM ลด 50–68% ส่วนแบบ embedding ลด 9–13%
  ([[kumar-2026-finreflectkg]] p. 8 Table 3, p. 10) · ข้อผิดพลาดของ triplet ที่พบบ่อยที่สุดคือเวลาไม่ตรง และ LLM judge เชื่อ triplet มากกว่าข้อความ (p. 10)
- **ดึง entity และความสัมพันธ์ด้วยโมเดลเล็กแทน LLM:** GLiNER-Relex (encoder DeBERTa-v3-large) ดึงทั้งสองอย่างพร้อมกันตาม label ที่กำหนดเอง Micro-F1 เฉลี่ย 25.6% บน 4 benchmark เทียบ GPT-5-mini 22.1% และเร็วกว่าราว 70 เท่า
  ([[stepanov-2026-gliner-relex]] p. 12–13 Table 2) · ยังไม่ได้ทดสอบกับข้อความการเงิน ผู้เขียนระบุว่าความแม่นยำลดในข้อความที่มี entity หนาแน่น และยังไม่ได้เทียบ GraphRAG ที่ใช้โมเดลนี้กับที่ใช้ LLM (p. 14–15)
- **ต้นฉบับของ GLiNER:** NER แบบ zero-shot ที่จับคู่ช่วงคำกับชื่อชนิด entity ใน encoder ขนาด 50M–0.3B ได้ F1 เฉลี่ย 60.9 บน OOD benchmark เทียบ ChatGPT 47.5 (ตัวเลขคู่เทียบคัดจาก paper อื่น)
  ([[zaratiana-2024-gliner]] p. 5367 Table 1) · ไม่มีชุดข้อมูลการเงิน และคืนแค่ span กับชนิด ไม่เชื่อมกับ ID อย่าง ticker (p. 5366, 5368)
- **GLiNER แบบ bi-encoder** (รุ่นที่ Bastakoti ใช้) แยก encoder ของชนิดกับข้อความ ความแม่นยำใกล้รุ่นเดิม (F1 เฉลี่ย 49.7% บน 19 ชุด) แต่เร็วกว่ามากเมื่อมีชนิดจำนวนมาก และเสนอ GLiNKER สำหรับ entity linking โดยไม่มีผลประเมิน
  ([[stepanov-2026-gliner-biencoder]] p. 7–11 Table 1–4)
- **FinBERT** (ที่ Bastakoti ใช้ถ่วงน้ำหนักเส้น) จำแนก sentiment ระดับประโยคต่อบริษัทเดียว accuracy 0.86 บน Financial PhraseBank แต่ BERT ที่ไม่ฝึกต่อได้ 0.85 แทบเท่ากัน ([[araci-2019-finbert]] p. 6–7 Table 2, 4)
  · ไม่ได้วัดความสัมพันธ์ระหว่างสองบริษัท การใช้คะแนนเป็นน้ำหนักเส้นจึงเป็นการใช้นอกงานที่ถูกประเมิน (interpretation เรา)
- ถ้าใช้ LLM สร้าง graph เพื่อ backtest จะเสี่ยง look-ahead ตามกติกาข้อ 5 ของ pack quant ดู [[look-ahead-bias]]

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[edge-2024-graphrag]] | เพิ่ม | นิยาม vector RAG กับ GraphRAG · pipeline สร้าง graph ด้วย LLM + Leiden · ชนะ vector RAG บนคำถามระดับทั้งคลังตามการตัดสินของ LLM | p. 1–11 |
| [[guo-2025-lightrag]] | เพิ่ม / ยืนยัน | วิธี graph แบบไม่มี community ค้นด้วย keyword สองระดับ · ยืนยันว่า graph ชนะ RAG แบบ chunk บนคำถามระดับทั้งคลัง (LLM ตัดสิน) · สูสีกับ GraphRAG ยกเว้น diversity · ถูกกว่าและอัปเดตได้ | p. 10748–10756 |
| [[rasmussen-2025-zep-graphiti]] | เพิ่ม | graph แบบ bi-temporal ที่ยกเลิก fact เก่าด้วย LLM · ประเมินบนหน่วยความจำบทสนทนาที่มีคำตอบอ้างอิง ไม่ใช่คลังเอกสาร | p. 2–8 |
| [[bastakoti-2026-graph-rag-sentiment]] | ยืนยัน | ข้อมูลข่าวหุ้น: graph ช่วยคำถามที่โยงหลายบริษัท แต่ไม่ช่วยหรือแย่ลงในคำถามหุ้นตัวเดียว (สอดคล้องกับ Han) · ตัวอย่างเล็กและคำตอบอ้างอิงจาก LLM | p. 4–5 |
| [[barry-2025-graphrag-finance]] | เพิ่ม | graph/fact ช่วยความสอดคล้องกับ context และลด token บน filing แต่ไม่ได้วัดความถูกต้อง · ตัวเลขใน abstract ตรวจกับตารางไม่ได้ | pdf p. 5–8 |
| [[lee-2026-stock-kg-reasoning]] | เพิ่ม | graph หุ้นจากข้อมูลโครงสร้าง (ไม่ใช้ LLM สร้าง) + text-to-Cypher · ไม่มีการประเมินเชิงปริมาณ | pdf p. 2–6 |
| [[li-2025-finkario]] | เพิ่ม | event graph จากบทวิเคราะห์ + RAG สองขั้นเป็นสัญญาณเทรด · backtest สั้น ไม่หักค่าธรรมเนียม LLM อาจรู้อนาคต · ตัวเลขในเนื้อความกับตาราง ablation ไม่ตรงกัน | pdf p. 3–9 |
| [[kumar-2026-finreflectkg]] | เพิ่ม / ยืนยัน | triplet จาก LLM บน 10-K มีข้อผิดพลาด (เวลา, entity แต่ง, ตัวเลข) และทำให้ตัวตรวจ hallucination แย่ลง · ยืนยันว่า graph จาก LLM ไม่ครบและผิดได้ (สอดคล้องกับ Han, Edge) | p. 4–10 |
| [[stepanov-2026-gliner-relex]] | เพิ่ม | โมเดลเล็กดึง entity + ความสัมพันธ์แบบ zero-shot เป็นทางเลือกแทน LLM ในขั้นสร้าง graph · F1 ยังต่ำและไม่ได้ทดสอบกับการเงิน | p. 4–15 |
| [[zaratiana-2024-gliner]] | เพิ่ม | ต้นฉบับ GLiNER: NER zero-shot ด้วย encoder เล็ก ดีกว่า ChatGPT บน benchmark ทั่วไป เป็นฐานของตัวดึง entity ที่ Bastakoti และ GLiNER-Relex ใช้ | p. 5365–5372 |
| [[stepanov-2026-gliner-biencoder]] | เพิ่ม | GLiNER bi-encoder: เร็วกว่าเมื่อชนิดมาก แม่นยำใกล้รุ่นเดิม · แนวทาง entity linking (GLiNKER) ยังไม่มีตัวเลข | p. 2–11 |
| [[araci-2019-finbert]] | เพิ่ม | ต้นทาง FinBERT: sentiment ระดับประโยคต่อบริษัทเดียว การฝึกต่อบนข่าวการเงินแทบไม่ช่วย | p. 3–9 |
| [[han-2026-rag-vs-graphrag]] | แย้ง (บางส่วน) | เมื่อคุมเงื่อนไขและวัดกับคำตอบอ้างอิง ไม่มีฝ่ายชนะตลอด · GraphRAG Global แพ้ RAG ในงานรายละเอียด · LLM-as-a-judge มี position bias | p. 4–7, 12 |

## ข้อมูลที่ขัดกัน
| เรื่อง | ฝั่งที่ 1 | ฝั่งที่ 2 |
|---|---|---|
| GraphRAG (community, global) ดีกว่า vector RAG หรือไม่ | ดีกว่าด้าน comprehensiveness 72–83% และ diversity 62–82% บนคำถามระดับทั้งคลังที่ LLM สร้าง ตัดสินด้วย LLM ([[edge-2024-graphrag]] p. 9 · arXiv v2 2025-02-19) | บนชุดข้อมูลที่มีคำตอบอ้างอิงของคน Global แพ้ RAG และการตัดสินด้วย LLM เปลี่ยนตามลำดับที่แสดง เมื่อเฉลี่ยสองลำดับ Global ชนะเฉพาะ diversity ส่วน RAG ชนะ comprehensiveness ([[han-2026-rag-vs-graphrag]] p. 7, 12 · KDD 2026) |
| มีงานก่อนหน้าที่ใช้ LLM แปลงคำถามเป็น query ของ graph กับข้อมูลการเงินหรือไม่ | ยังไม่มี ([[lee-2026-stock-kg-reasoning]] pdf p. 2 · arXiv v1 2025-11-16 / CIKM 2025) | มีแล้ว: HybridRAG ใช้ text-to-Cypher กับเอกสาร DORA/FFIEC ([[barry-2025-graphrag-finance]] pdf p. 5 · HAL 2025-01-22) |

ยังไม่เลือกฝั่งทั้งหมด: สองงานใช้คำถามต่างชนิดกัน (ระดับทั้งคลัง vs เฉพาะเรื่อง) แต่ position bias ที่ [[han-2026-rag-vs-graphrag]] พบทำให้ผลด้าน comprehensiveness ของ [[edge-2024-graphrag]] ต้องอ่านอย่างระวัง เพราะ [[edge-2024-graphrag]] ไม่ได้ระบุว่าสลับลำดับคำตอบ (p. 8) (interpretation เรา)

แถวที่สอง (ข้อเท็จจริงเรื่องงานก่อนหน้า): ถือฝั่งที่ 2 เพราะ [[barry-2025-graphrag-finance]] เผยแพร่ใน HAL ก่อน (2025-01-22) และบรรยาย text-to-Cypher ไว้จริง (pdf p. 5) แม้จะไม่ได้ประเมินส่วนนั้น (interpretation เรา)

## คำถามที่ยังเปิด
- RAG กับ GraphRAG เทียบกันอย่างไรบนงานที่มีคำตอบอ้างอิงชัดเจน (ตอบแล้ว 2026-12-01 ดู [[han-2026-rag-vs-graphrag]])
- วิธี graph ที่เบากว่า เช่น LightRAG (ingest แล้ว 2026-12-01 ดู [[guo-2025-lightrag]]) และ graph ที่มีมิติเวลาอย่าง Zep/Graphiti (ingest แล้ว 2026-12-01 ดู [[rasmussen-2025-zep-graphiti]])
- LightRAG ยังไม่มีผลบนชุดข้อมูลที่มีคำตอบอ้างอิง ([[han-2026-rag-vs-graphrag]] ไม่ได้รวม LightRAG ในการเทียบ)
- งานที่ใช้ graph RAG กับข้อมูลการเงินจัดการเรื่อง look-ahead และการแต่งความสัมพันธ์อย่างไร ([[bastakoti-2026-graph-rag-sentiment]] ไม่ได้จัดการ: ไม่ระบุช่วงข่าวและ graph ไม่ใช้วันเผยแพร่ · [[barry-2025-graphrag-finance]] ไม่ได้ทดสอบ แต่ผู้เขียนเชื่อว่า LLM จำ filing ไม่ได้ (pdf p. 6) · [[lee-2026-stock-kg-reasoning]] ไม่มีวันเผยแพร่ของงบและวันที่ของเส้นคู่แข่ง (pdf p. 3) · [[li-2025-finkario]] ให้ LLM ทำนายข้อมูลในอดีตโดยบอกวันที่ใน prompt และไม่ระบุ knowledge cutoff (pdf p. 4, 6) · [[kumar-2026-finreflectkg]] พบว่าข้อผิดพลาดที่พบบ่อยที่สุดของ triplet จาก 10-K คือเวลาไม่ตรง (p. 10) · ingest งาน graph RAG การเงินครบ 6 ชิ้นใน `reading-list.md` แล้ว 2026-12-01)

## เกี่ยวข้องกับ
- [[embeddings]] · [[asset-embeddings]] · [[look-ahead-bias]] · [[community-detection]] (Leiden ที่ GraphRAG ใช้ ดู [[traag-2019-leiden]])
- [[edge-2024-graphrag-explained]] · [[han-2026-rag-vs-graphrag-explained]] · [[guo-2025-lightrag-explained]] · [[rasmussen-2025-zep-graphiti-explained]] · [[bastakoti-2026-graph-rag-sentiment-explained]] · [[barry-2025-graphrag-finance-explained]] · [[lee-2026-stock-kg-reasoning-explained]] · [[li-2025-finkario-explained]] · [[kumar-2026-finreflectkg-explained]] · [[stepanov-2026-gliner-relex-explained]] · [[zaratiana-2024-gliner-explained]] · [[stepanov-2026-gliner-biencoder-explained]] · [[araci-2019-finbert-explained]]
