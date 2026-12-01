---
type: paper
citekey: bastakoti-2026-graph-rag-sentiment
title: "Graph-Augmented Retrieval for Cross-Entity Financial Sentiment Analysis: A Comparative Study"
authors: ["Rajan Bastakoti", "Sagar Bhetwal", "Nirajan Acharya", "Gaurav Kumar Gupta"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2606.00062"
url: "https://arxiv.org/abs/2606.00062"
working_paper: "arXiv:2606.00062v1 (19 May 2026) · ไม่ระบุว่าผ่าน peer review"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "Graph-RAG สองขั้นบนข่าวหุ้นเทคโนโลยี 10 ตัว (graph 59 entity เส้น INFLUENCES ถ่วงด้วย FinBERT) เทียบ vector RAG: entity recall ดีขึ้น 0.064 (p < 0.001) คุณภาพคำตอบเท่าเดิม · คำตอบอ้างอิงสร้างด้วย LLM ตัวเดียวกับผู้ตอบ ไม่มีราคาหรือผลตอบแทน และไม่ได้อธิบายว่าเส้นระหว่างหุ้นสร้างอย่างไร"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, finance]
created: 2026-12-01
---

# Graph-Augmented Retrieval for Cross-Entity Financial Sentiment Analysis: A Comparative Study

> อ่านจาก arXiv v1 (19 May 2026) `raw/pdf/bastakoti-2026-graph-rag-sentiment-wp.pdf` 6 หน้า sha256 `b3579d409d2c…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ไม่พบฉบับตีพิมพ์ ตัวเลขอาจต่างจากฉบับตีพิมพ์ (ถ้ามี)
> · **ไม่มีเลขหน้าพิมพ์บนกระดาษ** (รูปแบบ IEEE) เลขหน้าที่อ้างจึงเป็น pdf page · อ่านครบทุกหน้า
> · ข้อมูลใน Figure 1–5 อ่านจากภาพ (ไม่มีชั้นข้อความ) · ตัวเลขในตารางตรวจกับเนื้อความรอบข้างแล้ว

## สรุป 3 บรรทัด
- ระบบดึงข่าวหุ้นเทคโนโลยี 10 ตัว ตัดเป็น 1,477 chunk สร้าง graph ใน Neo4j ที่มี 59 entity เชื่อมกันด้วยเส้น INFLUENCES ซึ่งถ่วงด้วยความเข้มของ sentiment จาก FinBERT (p. 2–3)
- Graph-RAG ค้น chunk ด้วยเวกเตอร์ก่อน แล้วขยายไปหุ้นเพื่อนบ้านที่ความเข้ม > 0.7 · บนคำถาม 100 ข้อ entity recall ดีขึ้นจาก 0.860 เป็น 0.924 (p < 0.001) ส่วน semantic similarity แทบเท่าเดิม 0.8725 vs 0.8737 (p. 3–4 Table I)
- คำตอบอ้างอิงสร้างด้วย GPT-4o-mini ตัวเดียวกับที่ใช้ตอบ (p. 5) และไม่มีการทดสอบกับราคาหรือผลตอบแทน แม้ชื่อเรื่องจะเป็น sentiment analysis

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ข้อมูล: ข่าวของ 10 ticker (AAPL, GOOGL, MSFT, AMZN, TSLA, NVDA, META, NFLX, PLTR, DIS) ดึงด้วย Playwright และ BeautifulSoup มี URL และวันเผยแพร่ · Figure 1 ระบุว่าแหล่งคือ Yahoo Finance · ตัดเป็น 1,477 chunk · embed ด้วย bge-large-en-v1.5 (1,024 มิติ) | fact | p. 2 · p. 3 Fig. 1 |
| 2 | จำนวนบทความไม่ตรงกัน: abstract เขียน 255 บทความ ส่วน methodology เขียน "300+" · และ paper ไม่ระบุช่วงวันที่ของข่าว | open question | p. 1, 2 |
| 3 | graph: GLiNER ดึง entity 4 ประเภท (Stock Ticker, Equity Index, Investment Bank, Organization) · FinBERT ให้คะแนน sentiment · ความเข้ม I = ค่าสัมบูรณ์ของ (คะแนนบวก − คะแนนลบ) · ได้ 59 entity · Ticker เชื่อม Chunk ด้วย HAS_NEWS_CHUNK และ Ticker เชื่อม Ticker ด้วยเส้นมีทิศ INFLUENCES ที่ถ่วงด้วย sentiment และความเข้ม | fact | p. 3 สมการ 1 · Fig. 2 |
| 4 | paper ไม่อธิบายว่าเส้น INFLUENCES ระหว่างสองหุ้นเกิดขึ้นเมื่อไร (เช่น ถูกพูดถึงใน chunk เดียวกัน) ทิศของเส้นกำหนดอย่างไร และความเข้มระดับ chunk แปลงเป็นน้ำหนักเส้นอย่างไร · ความเข้มตามสมการ 1 วัดความแรงของ sentiment ใน chunk ไม่ได้วัดว่าหุ้นหนึ่งมีผลต่ออีกหุ้น | open question / interpretation (ของเรา) | p. 3 |
| 5 | baseline: FAISS inner product ค้น top 5 chunk ต่อเป็น context เดียว · Graph-RAG: ค้น top 5 chunk ใน Neo4j เป็น seed → จาก ticker ของ seed ไปหุ้นเพื่อนบ้านตามเส้น INFLUENCES ที่ความเข้ม > 0.7 → ดึง chunk ของเพื่อนบ้านไม่เกิน 2 ชิ้นที่ similarity > 0.2 · ใส่ชื่อเพื่อนบ้านและคะแนน sentiment ลง context | fact | p. 3 Fig. 3 |
| 6 | ทั้งสองระบบใช้ GPT-4o-mini (Azure) temperature 0.2 · คำถาม 100 ข้อ (Direct 30, Relational 70) · วัด semantic similarity กับคำตอบอ้างอิงและ entity recall บนทั้ง 100 ข้อ ทดสอบด้วย Wilcoxon signed-rank แบบด้านเดียว · RAGAS วัดบนตัวอย่างย่อย | fact | p. 1, 4 |
| 7 | คำตอบอ้างอิงสร้างด้วย GPT-4o-mini ซึ่งเป็นโมเดลเดียวกับที่ตอบ ผู้เขียนยอมรับว่าทำให้เกิด ceiling effect แต่ยืนยันว่าการเทียบระหว่างสองระบบยังใช้ได้ | fact / interpretation (ของผู้เขียน) | p. 5 |
| 8 | ผลรวม (n = 100): entity recall 0.860 → 0.924 (p = 0.000043) · semantic similarity 0.8725 → 0.8737 (p = 0.281, Cohen's d = 0.078) · ส่วน RAGAS: answer relevancy 0.7512 → 0.8679 · context precision 0.8689 → 0.9296 · faithfulness 0.8902 → 0.8702 · context recall 0.6486 → 0.6174 | fact | p. 4 Table I |
| 9 | "+6.4%" และ "+11.7%" ใน paper เป็นส่วนต่างของคะแนนบนสเกล 0–1 (0.064, 0.117) ไม่ใช่การเปลี่ยนแปลงสัมพัทธ์ · ส่วน latency +22.6% และ σ −80.1% เป็นค่าสัมพัทธ์ ใช้สองแบบปนกัน | interpretation (ของเรา) | p. 1, 4 Table I · คำนวณด้วยสคริปต์ด้านล่าง |
| 10 | RAGAS ใช้ตัวอย่างย่อยที่ขนาดไม่ตรงกัน: methodology เขียน 25 ข้อ แต่ Table II ใช้ 24 ข้อ (Direct 7, Relational 17) · Relational: answer relevancy 0.6971 → 0.8584 · Direct: context recall 0.8810 → 0.7619 | fact | p. 4 Table II |
| 11 | ablation τ บน 20 คำถาม: semantic similarity 0.8388 (τ 0.3), 0.8550 (τ 0.5), 0.8501 (τ 0.7) ผู้เขียนเรียกว่า inverted-U และเลือก τ = 0.5 · ผู้เขียนเองบอกให้อ่านเป็นทิศทางเท่านั้น | fact / interpretation (ของผู้เขียน) | p. 5 Table III, p. 6 |
| 12 | ใน Figure 5 ทั้งสามค่า τ อยู่ต่ำกว่าเส้น baseline 0.8725 และแถบ error ของทั้งสามจุดซ้อนกันกว้าง (อ่านจากภาพ) · ส่วนต่าง 0.0049 ระหว่าง τ 0.5 กับ 0.7 จึงแยกจากความบังเอิญไม่ได้ และ τ ถูกเลือกจากชุดที่ใช้ประเมินเอง | interpretation (ของเรา) | p. 5 Fig. 5, Table III |
| 13 | ต้นทุน: latency เฉลี่ย 9.03 vs 7.37 วินาที แต่ σ 0.96 vs 4.82 · Graph-RAG ใช้ token มากกว่า 79% (1,711 vs 955) · Graph-RAG ชนะ 52 ข้อ เสมอ 25 แพ้ 23 · แพ้บ่อยในคำถามข้อเท็จจริงของหุ้นตัวเดียว และหุ้นที่มีเส้นน้อย | fact | p. 5 |
| 14 | ผู้เขียนสรุปว่า Graph-RAG ไม่ได้ดีกว่าทุกกรณี แต่แลกความแม่นกับความครอบคลุม และเสนอให้ส่งคำถามไปยังระบบตามความซับซ้อน | interpretation (ของผู้เขียน) | p. 5 |
| 15 | ไม่มีการทดสอบกับราคาหรือผลตอบแทน ไม่มีการแบ่งช่วงเวลา และ graph ไม่ใช้วันเผยแพร่ของข่าว · ถ้าจะใช้กับ backtest ต้องสร้าง graph จากข่าวที่เผยแพร่ก่อนวันตัดสินใจเท่านั้น และ GPT-4o-mini ที่ใช้ตอบรู้อนาคตของช่วงทดสอบ | interpretation (ของเรา) | p. 2–5 |

เลขหน้า: ไม่มีเลขพิมพ์บนหน้า ใช้ pdf page (หน้า 1–6)

claim 9 และ 12 ตรวจด้วย `python -c "print((9.03/7.37-1)*100,(0.96/4.82-1)*100,(1711/955-1)*100,(1.689/2.696-1)*100,0.8550-0.8501)"` ได้ 22.52, −80.08, 79.2, −37.35, 0.0049 (latency ต่างจากที่พิมพ์ 22.6% เล็กน้อย น่าจะมาจากการปัดเศษของค่าเฉลี่ย)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ข่าวหุ้นเทคโนโลยีและสื่อ 10 ตัวจาก Yahoo Finance (ตาม Figure 1) จำนวน 255 หรือ 300+ บทความ ไม่ระบุช่วงเวลา (p. 1–3)
- **graph:** Neo4j AuraDB 59 entity · GLiNER (`knowledgator/gliner-bi-large-v2.0`) และ FinBERT (`ProsusAI/finbert`) ไม่ใช้ LLM ในการสร้าง graph (p. 3)
- **เงื่อนไขที่เทียบ:** vector RAG (FAISS top 5) vs Graph-RAG สองขั้น (top 5 seed + เพื่อนบ้าน τ = 0.7) · ablation τ ∈ {0.3, 0.5, 0.7} (p. 3, 5)
- **การประเมิน:** คำถาม 100 ข้อพร้อมคำตอบอ้างอิงที่ GPT-4o-mini สร้าง · Wilcoxon แบบด้านเดียว · RAGAS บน 24–25 ข้อ (p. 4–5)
- ไม่มี signal เทรด ไม่มีพอร์ต ไม่มีค่าธรรมเนียม

## ใช้กับงานเราอย่างไร
- เป็น paper แรกใน vault ที่ใช้ graph RAG กับข้อมูลหุ้นจริง เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ดูหน้า [[retrieval-augmented-generation]]
- **ส่วนที่น่าสนใจ:** สร้าง graph ด้วยโมเดลเฉพาะทางขนาดเล็ก (GLiNER, FinBERT) ไม่ใช้ LLM (claim 3) ซึ่งเลี่ยงปัญหาที่ LLM ใหญ่รู้อนาคตได้บางส่วน แต่ต้องตรวจว่าข้อมูลที่โมเดลเหล่านี้ฝึกมาครอบคลุมช่วงไหน (interpretation ของเรา)
- **ต่างจากงานเรา:**
  - graph หุ้น–หุ้นมาจากการที่ข่าวพูดถึงหุ้นด้วยกันและ sentiment ไม่ได้มาจากการถือร่วม และนิยามเส้นไม่ชัด (claim 4)
  - universe มี 10 ตัว ทั้งหมดเป็นหุ้นเทคโนโลยีขนาดใหญ่ ส่วนโปรโตคอล v1 ต้องการ universe กว้าง
  - วัดคุณภาพคำตอบเทียบกับคำตอบของ LLM ไม่ได้วัดผลตอบแทน
  - การเลือก τ จากชุดประเมินเดียวกันคือสิ่งที่โปรโตคอล v1 ข้อ 4 ห้าม (เลือกค่าเกณฑ์บน in-sample เท่านั้น)

## Open questions
- เส้น INFLUENCES ระหว่างหุ้นสร้างอย่างไร มีทิศอย่างไร (claim 4) ถ้าไม่มีคำอธิบายนี้ ผลซ้ำไม่ได้
- ช่วงเวลาของข่าว และจำนวนบทความที่แท้ (255 หรือ 300+) (claim 2)
- ถ้าใช้คำตอบอ้างอิงจากคนหรือจาก LLM ตัวอื่น ผลจะเปลี่ยนไหม (claim 7)
- งาน graph RAG การเงินชิ้นอื่นใน `reading-list.md` (Lee 2026, Li 2025, Kumar 2026) ใช้ข้อมูลและการประเมินแบบไหน · Barry 2025 ingest แล้ว ([[barry-2025-graphrag-finance]]) และไม่มีตัวเลข "9–43 เท่า" ที่ paper นี้อ้าง (p. 1) ตัวเลขนี้อยู่ใน [[edge-2024-graphrag]] (p. 10)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[bastakoti-2026-graph-rag-sentiment-explained]]
- paper: [[edge-2024-graphrag]] (ที่ paper นี้อ้าง) · [[guo-2025-lightrag]] · [[han-2026-rag-vs-graphrag]]
- hypothesis: [[H-004]]
