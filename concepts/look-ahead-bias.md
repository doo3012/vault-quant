---
type: concept
title: "Look-ahead bias ใน backtest"
summary: "การใช้ข้อมูลที่ยังไม่มีให้ใช้ ณ เวลาตัดสินใจ ทำให้ backtest ดีเกินจริง · กันได้ด้วยการเลื่อน position หนึ่งงวดและใช้วันที่ข้อมูลเผยแพร่จริง (เช่น 13F ยื่นภายใน 45 วัน)"
aliases: ["look-ahead", "lookahead bias", "point-in-time", "data leakage"]
model: "claude-opus-5-5 · Gemini 4 Neon · Gemini 4 Carbon"
tags: [concept]
created: 2026-11-30
---

# Look-ahead bias ใน backtest

## นิยาม
backtest ใช้ข้อมูลที่ ณ เวลาตัดสินใจจริงยังไม่มีใครรู้ เช่น ใช้ราคาปิดวันนี้เทรดที่ราคาปิดวันนี้ หรือใช้รายงานก่อนวันที่มันเผยแพร่
([[popquants-statistical-arbitrage-workshop-2026]] p. 39 (OCR), p. 61)

## ทำไมสำคัญ
ผลที่ได้จะดีเกินจริงและหายไปเมื่อเทรดจริง กติกาข้อ 5–6 ของ pack quant ใน vault นี้ตั้งขึ้นเพื่อกันเรื่องนี้

## สิ่งที่เรารู้ตอนนี้
- วิธีพื้นฐาน: ให้ position วันนี้เท่ากับ target ที่คำนวณเมื่อวาน หรือตัดสินใจจากราคาปิดวัน t แล้วรับผลตอบแทนวัน t+1
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 61, 95)
- โค้ดสอน Strategy 3 ของ PopQuants เลื่อนทั้งสถิติย้อนหลัง 60 วันและ target ด้วย shift(1) ก่อนคูณผลตอบแทนรายวัน ([[popquants-13f-word2vec-strategy3-2026]] p. 17 · ยืนยัน [[popquants-statistical-arbitrage-workshop-2026]] p. 95)
- ข้อมูลที่เผยแพร่ล่าช้าต้องใช้ตามวันที่เผยแพร่: สไลด์ระบุว่า 13F ต้องยื่นภายใน 45 วันหลังสิ้นไตรมาส และโค้ดเริ่มใช้ที่ quarter-end + 46 วัน
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 27 (OCR), p. 79)
- ความล่าช้าในการเทรดมีผลมาก: สไลด์รายงานว่าในบทความ Triangulated alpha ลดลงราวครึ่งหนึ่งเมื่อเลื่อนการเทรดไปหนึ่งวัน (เราอ้างผ่านสไลด์ ยังไม่ได้อ่านบทความ)
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 36 (OCR: claude-opus-5-5))

- text embeddings จากโมเดล AI สำเร็จรูป (Cohere, OpenAI) เป็น snapshot ปัจจุบัน จึงใช้ backtest ย้อนหลังไม่ได้เพราะมี look-ahead bias · [[gabaix-2025-asset-embeddings]] จึงทดสอบได้แค่ไตรมาสสุดท้าย (WP p. 24)
  ตรงกับกติกาข้อ 5 ของ pack quant เรื่องห้ามใช้ LLM ให้คะแนนข้อมูลในอดีต

- backtest ของ [[avellaneda-2010-statistical-arbitrage]] ประมาณค่าและเทรดที่ราคาปิดวันเดียวกัน (p. 22) ต่างจาก PopQuants ที่เลื่อนหนึ่งวัน · และเลือก cutoff ของ s-score จากช่วง 2000–2004 ซึ่งอยู่ใน backtest (p. 20)
  ทั้งสองข้อทำให้ผลที่รายงานน่าจะดีกว่าที่ทำได้จริง (interpretation เรา)
- GraphRAG สร้าง graph ด้วย LLM (gpt-4-turbo) ซึ่งเป็นการสรุปแบบ abstractive ที่อาจเติมความสัมพันธ์ที่ไม่ได้เขียนไว้ในเอกสาร ([[edge-2024-graphrag]] p. 5, 9)
  ถ้าใช้ graph แบบนี้ใน backtest จะเสี่ยงทั้ง look-ahead จากความรู้ของ LLM และความสัมพันธ์ที่ถูกแต่งขึ้น (interpretation เรา) ดู [[H-004]]
- LightRAG เพิ่มข้อมูลใหม่ด้วยการ union node และเส้นเข้ากับ graph เดิม โดยไม่เก็บวันที่ของความสัมพันธ์ และผู้เขียนระบุว่าการรองรับเวลาเป็นงานในอนาคต ([[guo-2025-lightrag]] p. 10748–10749, 10754)
  ถ้าใช้กับ backtest ต้องเก็บ snapshot ของ graph ณ วันตัดสินใจแต่ละงวดเอง มิฉะนั้น graph ที่ใช้จะมีความสัมพันธ์จากเอกสารที่ยังไม่เผยแพร่ ณ วันนั้น (interpretation เรา)
- โมเดลเล็กก็มีความเสี่ยงจากข้อมูลฝึก: GLiNER-Relex ฝึกด้วยข้อความเว็บ (FineWeb) ที่ Qwen3-32B และ Gemini ติดป้าย และไม่ระบุช่วงวันที่ของข้อความ ([[stepanov-2026-gliner-relex]] p. 9) · GLiNER bi-encoder ก็ฝึกด้วยข้อความเว็บที่ GPT-4o ติดป้ายโดยไม่ระบุช่วงวันที่ ([[stepanov-2026-gliner-biencoder]] p. 5) · ถ้าใช้ใน backtest ต้องถือว่าโมเดลอาจเห็นข้อความหลังช่วง in-sample (interpretation เรา)
  · ตัวอย่างฝั่งตรงข้าม: FinBERT ฝึกต่อด้วยข่าว Reuters ช่วง 2008–2010 ซึ่งระบุช่วงวันที่ไว้ชัด ([[araci-2019-finbert]] p. 4) จึงประเมินความเสี่ยงได้ แต่ต้องยืนยันว่า weights ที่ใช้จริงมาจากงานนี้ (interpretation เรา)
- triplet ที่ LLM ดึงจาก 10-K ผิดบ่อยที่สุดเรื่องเวลา (ข้อมูลผูกกับงวดผิด) รองลงมาคือ entity ที่ถูกแต่งและตัวเลขผิด ([[kumar-2026-finreflectkg]] p. 10) · ถ้า graph ของเราดึงความสัมพันธ์จาก filing ต้องตรวจงวดและวันเผยแพร่ของทุกความสัมพันธ์ (interpretation เรา)
- backtest ของ [[li-2025-finkario]] ให้ LLM ทำนายขึ้น/ลงของหุ้นในช่วง ส.ค. 2024 – มี.ค. 2025 โดยบอกวันที่ใน prompt ("Today is Sep 1st 2024") (pdf p. 4 Figure 2) แต่การบอกวันที่ไม่ได้ลบความรู้หลังวันนั้นออกจากโมเดล
  · baseline Qwen3-8B อ้างอิง technical report ปี 2025 (arXiv:2505.09388) ซึ่งออกหลังช่วงทดสอบจบ และ paper ไม่ระบุ knowledge cutoff ของโมเดลใด (pdf p. 6, 10) · ขั้นปรับคุณภาพเติมค่าจาก Tushare โดยไม่ระบุว่าเป็นค่า ณ วันไหน (pdf p. 5) (interpretation เรา)
- graph หุ้นเกาหลีของ [[lee-2026-stock-kg-reasoning]] ผูกงบการเงินกับงวด (ไตรมาส/ปี) ไม่มีวันเผยแพร่ และเส้นคู่แข่งไม่มีวันที่ (pdf p. 3 Figure 3) จึงสร้างภาพ ณ วันในอดีตไม่ได้ · และ case study ให้ GPT-4.1 คัดหุ้น "ราคาถูก" จากข้อมูล 2023–2025 (pdf p. 4) ซึ่งถ้านำไป backtest จะชนกติกาข้อ 5 (interpretation เรา)
- KG-RAG ของ [[barry-2025-graphrag-finance]] สร้าง schema ของ graph จากคำถามในชุดที่ใช้ทดสอบ (pdf p. 5) ซึ่งเป็นการที่ข้อมูลชุดทดสอบรั่วเข้าการออกแบบวิธี ใน backtest เทียบได้กับการออกแบบ feature หลังเห็น out-of-sample (interpretation เรา)
  · ผู้เขียนเลือก filing เพราะเชื่อว่า LLM จำไม่ได้ (pdf p. 6) แต่ไม่ได้ทดสอบ จึงไม่ใช่หลักฐานว่าใช้ LLM กับ filing ในอดีตได้โดยไม่มี look-ahead (interpretation เรา)
- graph หุ้นจากข่าวของ [[bastakoti-2026-graph-rag-sentiment]] เก็บ URL และวันเผยแพร่ของข่าว แต่ไม่ได้ใช้วันที่ในการสร้าง graph หรือค้น และไม่ระบุช่วงเวลาของข่าว (p. 2–3) · ถ้านำแนวนี้ไป backtest ต้องกรองข่าวตามวันเผยแพร่ก่อนวันตัดสินใจ (interpretation เรา)
- Graphiti เก็บเวลาสองแกนบนทุกเส้น: ช่วงที่ fact เป็นจริง (t_valid, t_invalid) และเวลาที่ระบบบันทึก/ยกเลิก (t′created, t′expired) ([[rasmussen-2025-zep-graphiti]] p. 2–3)
  สำหรับ backtest แกนที่ต้องกรองคือเวลาที่รู้ (≈ วันเผยแพร่) ไม่ใช่เวลาที่เป็นจริง เพราะ t_valid ย้อนไปก่อนวันเผยแพร่ได้ · ใน 13F เทียบได้กับวันยื่น vs วันสิ้นงวด (interpretation เรา)
  · Graphiti ให้ข้อมูลที่เข้าทีหลังชนะเมื่อขัดกัน (p. 3) ถ้าป้อนเอกสารย้อนหลังไม่ตามลำดับวันเผยแพร่ แกนเวลาที่ระบบรู้จะไม่ตรงกับวันเผยแพร่ (interpretation เรา)

- universe แบบ point-in-time: [[korniejczuk-2024-graph-clustering]] ใช้รายชื่อ S&P 500 ในอดีตจาก GitHub ของ Farrell ให้เปิดสถานะได้เฉพาะหุ้นที่อยู่ในดัชนี ณ วันนั้น (p. 5) ซึ่งกัน survivorship bias ได้ส่วนหนึ่ง
  · แต่ช่วง out-of-sample ถูกใช้ซ้ำในทุก sensitivity analysis และการเลือกความถี่ rebalance ตัดสินหลังเห็นผลช่วงที่รวม out-of-sample (p. 7–8, 22, 30) ซึ่งเป็นการรั่วของข้อมูลชุดทดสอบเข้าการออกแบบแบบเดียวกับ schema ของ [[barry-2025-graphrag-finance]] (interpretation เรา)
  · และกำไรหลักมาจาก ticker ที่ผู้เขียนบรรยายว่า volume ต่ำ (p. 20) ซึ่งอาจเป็นราคาของบริษัทอื่นที่ใช้ ticker ซ้ำ รายชื่อ point-in-time จึงต้องผูกกับรหัสที่ไม่เปลี่ยน (เช่น CUSIP หรือ PERMNO) ไม่ใช่ ticker (interpretation เรา ยังไม่ได้ตรวจ)

- universe point-in-time ที่ครบกว่า: [[zhu-2026-graph-factor-statarb]] ใช้ตาราง membership ของ S&P 500 ใน CRSP ผูกด้วย PERMNO และรวม delisting return ของวันสุดท้าย (WP p. 10) ซึ่งกันทั้ง survivorship และปัญหา ticker เปลี่ยนเจ้าของที่พบใน [[korniejczuk-2024-graph-clustering]]
  · แต่ข้อมูล macro รายเดือนจาก FRED-MD ถูกใช้เป็นค่า "ณ วันเดียวกัน" โดย paper ไม่บอกว่าเลื่อนตามวันเผยแพร่หรือใช้ข้อมูลรุ่นไหน (WP p. 10–12) · ข้อมูลที่เผยแพร่เป็นงวดต้องใช้ตามวันเผยแพร่ เหมือนที่โปรโตคอล v1 ทำกับ 13F (interpretation เรา)
- **survivorship bias จากรายชื่อดัชนียุคหลัง:** [[ramos-requena-2020-pair-formation]] ทดสอบช่วง 1999–2003 และ 2007–2012 ด้วยรายชื่อหุ้น Nasdaq 100 Tech 36 ตัวที่มีหุ้นเข้าตลาดทีหลัง (เช่น FB, GOOG, GOOGL, AVGO, BIDU, VRSK) และเลือกเฉพาะสองช่วงวิกฤตที่งานก่อนหน้าของผู้เขียนพบว่าทำกำไรได้ (p. 5, 10 Table A1) (interpretation เรา)
- **ความผิดพลาดที่ไม่ใช่ look-ahead แต่ทำ backtest ดีเกินจริงได้แรงกว่า (phantom mean reversion):** ใน pairs trading ที่ปรับ `(α_t, β_t)` ตามเวลา แม้ไม่มี look-ahead เลย แต่ถ้าคิด P&L เป็น `q_{t−1}(s_t − s_{t−1})` จะมีพจน์หลอก `−q_{t−1}(Δβ_t x_t + Δα_t)` ทำให้ได้ Sharpe +4.4 ถึง +14.8 บน random walk อิสระ และลอดด่านสถิติบนอนุกรมผลตอบแทนทั้งหมด (DSR, bootstrap) · กันได้ด้วยการคิด P&L จากขาหุ้นจริง (`q_{t−1}(Δy_t − β_{t−1}Δx_t)`) และรัน random-walk null test ([[shcherbyna-2026-phantom-mean-reversion]] WP p. 1–3, 5–6)
- **warm-up overlap และการจับคู่เวลาในโค้ด Kalman dynamic hedge:** ใน [[marupanthorn-statarb-notebook-2026]] (Cell 36) ฟังก์ชัน `initial_regression(y, x, n=60)` ประมาณค่าตั้งต้นจาก 60 วันแรกแล้วรัน Kalman filter ซ้ำทับตั้งแต่วันที่ 0 ในช่วง 60 วันเดิม และในตารางผลลัพธ์บันทึก `beta` ที่อัปเดตหลังเห็นราคาวัน `t` ไว้แถวเดียวกับ one-step innovation ก่อนเห็นวัน `t` · ถ้านำโค้ดลักษณะนี้ไปต่อยอดคำนวณ P&L ต้องแยกช่วง warm-up ออกจากช่วงเทรด และจับคู่ `beta_t` กับผลตอบแทนวัน `t+1` เท่านั้น (interpretation เรา)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | lag หนึ่งวันระหว่างสัญญาณกับ position · ใช้ 13F หลัง quarter-end + 46 วัน · alpha ลดเมื่อเทรดช้าหนึ่งวัน | p. 27, 36, 61, 79, 95 |
| [[gabaix-2025-asset-embeddings]] | เพิ่ม | text embeddings สำเร็จรูปมี look-ahead จึง backtest ย้อนหลังไม่ได้ | WP p. 24 |
| [[popquants-13f-word2vec-strategy3-2026]] | ยืนยัน | shift(1) ทั้ง rolling mean/SD และ target ก่อนคูณผลตอบแทนวัน t+1 | p. 17 |
| [[avellaneda-2010-statistical-arbitrage]] | เพิ่ม | ตัวอย่าง backtest ที่เทรดราคาปิดวันเดียวกับสัญญาณ และ calibrate cutoff ในช่วง backtest | p. 20, 22 |
| [[edge-2024-graphrag]] | เพิ่ม | graph ที่ LLM สร้างจากเอกสารเสี่ยง look-ahead และความสัมพันธ์ที่ถูกแต่ง ถ้านำไปใช้ใน backtest | p. 5, 9 |
| [[araci-2019-finbert]] | เพิ่ม | ตัวอย่างโมเดลที่ข้อมูลฝึกมีช่วงวันที่ชัด (Reuters 2008–2010) ประเมิน look-ahead ได้ | p. 4 |
| [[stepanov-2026-gliner-biencoder]] | ยืนยัน | โมเดลเล็กอีกตัวที่ข้อมูลฝึกติดป้ายด้วย LLM ใหญ่และไม่ระบุช่วงวันที่ | p. 5 |
| [[stepanov-2026-gliner-relex]] | เพิ่ม | โมเดลเล็กสำหรับดึงความสัมพันธ์ฝึกด้วยข้อความเว็บที่ LLM ติดป้าย โดยไม่ระบุช่วงวันที่ของข้อความ | p. 9 |
| [[kumar-2026-finreflectkg]] | เพิ่ม | ข้อผิดพลาดที่พบบ่อยที่สุดของ triplet ที่ LLM ดึงจาก 10-K คือเวลาไม่ตรง · และเลือกค่าเกณฑ์บนชุดที่รายงานผล | p. 8, 10 |
| [[li-2025-finkario]] | เพิ่ม | backtest ที่ให้ LLM ทำนายทิศทางหุ้นย้อนหลังโดยบอกวันที่ใน prompt · baseline บางตัวออกหลังช่วงทดสอบ · ค่าที่เติมจากฐานข้อมูลไม่ระบุวันที่ | pdf p. 4–6, 10 |
| [[lee-2026-stock-kg-reasoning]] | เพิ่ม | graph หุ้นที่ผูกงบกับงวดแต่ไม่มีวันเผยแพร่ และเส้นคู่แข่งไม่มีวันที่ · ให้ LLM คัดหุ้นจากข้อมูลย้อนหลัง | pdf p. 3–6 |
| [[barry-2025-graphrag-finance]] | เพิ่ม | schema ของ graph สร้างจากคำถามที่ใช้ทดสอบ (ข้อมูลชุดทดสอบรั่วเข้าการออกแบบ) · ผู้เขียนเชื่อว่า LLM จำ filing ไม่ได้แต่ไม่ได้ทดสอบ | pdf p. 5–6 |
| [[bastakoti-2026-graph-rag-sentiment]] | เพิ่ม | ตัวอย่าง graph หุ้นจากข่าวที่เก็บวันเผยแพร่แต่ไม่ใช้ในการสร้าง graph และไม่ระบุช่วงข่าว จึงสร้าง graph ณ วันในอดีตไม่ได้ | p. 2–3 |
| [[rasmussen-2025-zep-graphiti]] | เพิ่ม | เวลาสองแกน (เป็นจริง vs รู้เมื่อไร) เป็นโครงสร้างที่ใช้ทำ point-in-time graph ได้ แต่การดึง fact และเวลาใช้ LLM | p. 2–3 |
| [[guo-2025-lightrag]] | เพิ่ม | graph ที่อัปเดตด้วย union ไม่เก็บวันที่ ต้องเก็บ snapshot เองเพื่อให้เป็น point-in-time | p. 10748–10749, 10754 |
| [[zhu-2026-graph-factor-statarb]] | เพิ่ม | ตัวอย่าง universe point-in-time ที่ดี (รายชื่อ S&P 500 ในอดีตจาก CRSP ผูก PERMNO รวม delisting return) แต่ใช้ macro รายเดือน "ณ วันเดียวกัน" โดยไม่บอกการจัดการวันเผยแพร่ และเปิดสถานะที่ราคาปิดเดียวกับสัญญาณ | WP p. 10–12, 18 |
| [[korniejczuk-2024-graph-clustering]] | เพิ่ม | ใช้รายชื่อ S&P 500 ในอดีต (point-in-time universe) แต่ใช้ช่วง out-of-sample ซ้ำในการเลือกค่า และราคาจาก Yahoo ที่ ticker อาจเปลี่ยนเจ้าของ | p. 5, 7–8, 20–30 |
| [[ramos-requena-2020-pair-formation]] | เพิ่ม | ตัวอย่าง survivorship bias (ใช้รายชื่อ Nasdaq 100 Tech ปัจจุบันย้อนไป 1999–2003) และเลือกเฉพาะสองช่วงวิกฤตที่รู้ผลล่วงหน้า | p. 5, 10 Table A1 |
| [[shcherbyna-2026-phantom-mean-reversion]] | เพิ่ม | แยก accounting bug ของ rolling/Kalman hedge (`Δspread` แทนขาหุ้นจริง) ออกจาก look-ahead bias · เกิดแม้ causal ล้วนๆ และลอดด่าน DSR/bootstrap · กันด้วย leg P&L + random-walk null test | WP p. 1–6 |
| [[clegg-2018-partial-cointegration]] | เพิ่ม | ใช้ S&P 500 point-in-time พร้อม delisting return แต่ไม่ระบุ lag 1 วันชัดเจนหลังประมาณ M_t ณ สิ้นวัน และมี loading ด้าน short-term reversal สูง | WP p. 11–12, 17–18, 27 |
| [[marupanthorn-statarb-notebook-2026]] | เพิ่ม | ตัวอย่างโค้ด Kalman ที่วนลูปซ้ำทับช่วง warm-up 60 วันแรก และเก็บ posterior beta_t แถวเดียวกับ pre-update innovation (ต้องเลื่อนไปคูณ return t+1 เมื่อทำ backtest) | Cell 36, 41 |

## ข้อมูลที่ขัดกัน
(ยังไม่มี)

## คำถามที่ยังเปิด
- ข้อมูล 13F ที่แก้ไขย้อนหลัง (amendment) จัดการแบบ point-in-time อย่างไร ผู้สอนระบุว่ายังต้องตรวจ (p. 98)

## เกี่ยวข้องกับ
- [[asset-embeddings]] · [[statistical-arbitrage]]
