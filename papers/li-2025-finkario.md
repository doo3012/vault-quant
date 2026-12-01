---
type: paper
citekey: li-2025-finkario
title: "FinKario: Event-Enhanced Automated Construction of Financial Knowledge Graph"
authors: ["Xiang Li", "Penglei Sun", "Wanyun Zhou", "Zikai Wei", "Yongqi Zhang", "Xiaowen Chu"]
year: 2025
journal: ""
doi: "10.48550/arXiv.2508.00961"
url: "https://arxiv.org/abs/2508.00961"
working_paper: "arXiv:2508.00961v1 (1 Aug 2025) · ใช้ template ACM ที่ยังเป็นค่าตัวอย่าง (Conference'17, DOI nnnnnnn) จึงยังไม่ได้ตีพิมพ์"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "LLM สร้าง knowledge graph จากบทวิเคราะห์หุ้นจีน (East Money, ส.ค. 2024 – ก.พ. 2025) แล้วใช้ RAG สองขั้นให้ LLM ทำนายขึ้น/ลงรายสัปดาห์ · backtest long-only ราว 6 เดือนได้ ARR 2.633 Sharpe 4.926 accuracy 0.581 · ไม่มีค่าธรรมเนียม ไม่มี significance test ผลกระจุกช่วง ก.พ. 2025 และ baseline บางตัวเป็นโมเดลที่ออกหลังช่วงทดสอบ (look-ahead)"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, finance, backtest]
created: 2026-12-01
---

# FinKario: Event-Enhanced Automated Construction of Financial Knowledge Graph

> อ่านจาก arXiv v1 (1 Aug 2025) `raw/pdf/li-2025-finkario-wp.pdf` 14 หน้า sha256 `6f18c91003eb…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ยังใช้ template ACM ที่ไม่ได้กรอก (Conference'17) ตัวเลขอาจเปลี่ยนถ้ามีฉบับตีพิมพ์
> · **ไม่มีเลขหน้าพิมพ์** เลขหน้าที่อ้างเป็น pdf page · อ่านครบทุกหน้ารวมภาคผนวก
> · ค่าในตาราง Table 2–5 ตรวจกับเนื้อความแล้ว · เส้น NAV ใน Figure 5 อ่านจากภาพเท่านั้น
> · paper นี้มีตัวเลข backtest ของผู้เขียน เราคัดตามที่พิมพ์ ไม่ใช่ผลการทดลองของเรา

## สรุป 3 บรรทัด
- ให้ LLM (GPT-4o-mini ในขั้นปรับคุณภาพ) ดึง attribute และ event จากบทวิเคราะห์หุ้นของ East Money ได้ graph 305,360 entity, 9,625 triple, 19 ชนิดความสัมพันธ์ แล้วใช้ RAG สองขั้นให้ LLM ทำนายว่าหุ้นจะขึ้นหรือลงในสัปดาห์ถัดไป (pdf p. 1–6)
- backtest long-only รายสัปดาห์ บทวิเคราะห์ 2024-08-28 ถึง 2025-02-28 ราคาถึง 2025-03-07: FinKario-RAG ได้ ARR 2.633, Sharpe 4.926, MDD 0.172, accuracy 0.581 สูงสุดในตาราง (pdf p. 6–8 Table 2)
- ส่วนต่าง accuracy กับ baseline ที่ดีที่สุดคือ 0.006 (0.581 vs 0.575) ไม่มีค่าธรรมเนียม ไม่มี significance test และจาก Figure 5 ผลส่วนใหญ่เกิดในช่วง ก.พ.–มี.ค. 2025 (pdf p. 7–8)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ข้อมูล: บทวิเคราะห์หุ้นจาก East Money 2024-08-28 ถึง 2025-02-28 · ราคาจาก Tushare ถึง 2025-03-07 · องค์ประกอบดัชนีและ industry จาก Wind · ตลาดหุ้นจีน | fact | pdf p. 2, 6 |
| 2 | graph สองส่วน: attribute graph (industry, exchange, ราคาเป้า, rating, ผู้ถือหุ้นใหญ่, ความเสี่ยง ฯลฯ 11 ชนิด) และ event graph (ตัวขับเคลื่อน 8 หมวด เช่น supply, demand, strategic action) · ทั้ง schema และการดึงข้อมูลใช้ LLM · ทุก triple มี timestamp | fact | pdf p. 3–5 · pdf p. 10 ภาคผนวก A |
| 3 | ขั้นปรับคุณภาพเติมค่าตัวเลขที่หายจาก Tushare และให้ GPT-4o-mini แก้ช่องที่ดึงไม่ได้ · paper บอกว่าขั้นนี้แก้ข้อมูลที่ "ล้าสมัย" ด้วย แต่ไม่ระบุว่าค่าที่เติมจาก Tushare เป็นค่า ณ วันไหน | fact / open question | pdf p. 2, 5 Algorithm 1 |
| 4 | RAG สองขั้น: ค้นหุ้นและวันที่ก่อน (coarse) แล้วค้น entity รอบข้าง (fine) สร้าง subgraph ส่งให้ LLM ออกผลเป็นขึ้น/ลง ความมั่นใจ และเหตุผล · ใน ablation ใช้ GPT-4o-mini ทั้งตอบและ embed | fact | pdf p. 5–6 · pdf p. 7 |
| 5 | กลยุทธ์: ถ้าได้สัญญาณซื้อในวัน t ซื้อที่ราคาปิดวัน t+1 ถือถึงวันทำการสุดท้ายของสัปดาห์ถัดไป · long-only · paper ไม่ระบุการถ่วงน้ำหนัก จำนวนหุ้นในพอร์ต หรือค่าธรรมเนียม | fact | pdf p. 6 |
| 6 | Table 2: FinKario-RAG ARR 2.633, VOL 0.534, SR 4.926, MDD 0.172, CR 15.315, ACC 0.581 · runner-up: Guolian-Minsheng ARR 2.012 ACC 0.575 · SOOCHOW SR 3.115 · CSI 300 ARR 0.392 SR 1.330 | fact | pdf p. 8 Table 2 |
| 7 | "ดีกว่า FinLLM 18.81%" และ "ดีกว่าสถาบัน 17.85%" เป็นส่วนต่างสัมพัทธ์ของ accuracy เทียบค่าเฉลี่ยกลุ่ม · คำนวณใหม่ได้ 18.81% (ส่วนต่างจริง 0.092) และ 17.78% (0.088) · "ดีกว่าวิธีค้นอื่น 12.70%" เป็นส่วนต่างเป็นจุด (0.127) ไม่ใช่ค่าสัมพัทธ์ (ซึ่งได้ 27.97%) | interpretation (ของเรา) | pdf p. 1–2, 8 Table 2, 4 · คำนวณด้วยสคริปต์ด้านล่าง |
| 8 | ช่วงทดสอบราว 6 เดือนรายสัปดาห์ ไม่มีการแบ่ง in-sample/out-of-sample ไม่มีค่าธรรมเนียม ไม่มี significance test หรือช่วงความเชื่อมั่น | fact | pdf p. 6–8 |
| 9 | Figure 5 (อ่านจากภาพ): NAV ของ FinKario-RAG อยู่ในกลุ่มเดียวกับ baseline ส่วนใหญ่จนถึงปลาย ม.ค. 2025 แล้วพุ่งขึ้นในช่วง ก.พ.–มี.ค. 2025 ไปราว 2.0 · ผู้เขียนอธิบายว่าพอร์ตกระจุกใน Electrical Equipment, Semiconductor และ Healthcare ซึ่งตรงกับช่วง rally ของหุ้นเทคโนโลยี ก.พ. 2025 | fact (อ่านจากภาพ) / interpretation (ของผู้เขียน) | pdf p. 7, 8 Figure 5, pdf p. 9 Figure 6 |
| 10 | ผลที่ดีกว่าจึงอาจมาจากการถือ sector ที่ขึ้นแรงในช่วงสั้นๆ ช่วงเดียว · paper ไม่ได้ปรับ beta ของตลาดหรือ sector | interpretation (ของเรา) | pdf p. 7–9 |
| 11 | look-ahead: baseline Qwen3-8B อ้างอิง technical report ปี 2025 (arXiv:2505.09388) ซึ่งออกหลังช่วงทดสอบจบ (มี.ค. 2025) · paper ไม่ระบุ knowledge cutoff ของ LLM ตัวใดเลย และ prompt บอกวันที่ให้โมเดล ("Today is Sep 1st 2024") ซึ่งไม่ได้กันโมเดลจากความรู้หลังวันนั้น | interpretation (ของเรา) | pdf p. 4 Figure 2, pdf p. 6, pdf p. 10 รายการอ้างอิง [33] |
| 12 | Ablation (Table 3): ตัด event graph ARR 0.386 SR 0.903 · ตัด attribute graph ARR 2.230 SR 4.691 แต่ ACC 0.433 · แต่เนื้อความบอกว่าตัด event graph แล้ว ARR ลดจาก 2.633 เป็น 0.336 และ SR เป็น 0.932 ซึ่งเป็นค่าของแถว "w/ Research report" ไม่ใช่ "w/o Event graph" · และเนื้อความบอกว่าตัด attribute graph ลดน้อยกว่า "ทุกตัวชี้วัด" ทั้งที่ ACC ลดมากกว่า | fact / open question | pdf p. 7, 8 Table 3 |
| 13 | Ablation (Table 4): Vanilla RAG ARR 0.377 SR 0.758 · LightRAG ARR 0.821 SR 1.313 · เนื้อความบอกว่า Vanilla RAG SR ลด 80.5% แต่คำนวณจากตารางได้ 84.6% และ "LightRAG ดีขึ้น 23.5% / 17.5%" คำนวณจากตารางไม่ได้ทั้งเทียบ Vanilla RAG และเทียบ FinKario-RAG | fact / open question | pdf p. 8 Table 4 · คำนวณด้วยสคริปต์ด้านล่าง |
| 14 | baseline สถาบัน: บริษัทหลักทรัพย์ 10 แห่งที่ออกบทวิเคราะห์อย่างน้อย 300 ฉบับ (ภาคผนวกเพิ่มเป็น 25 แห่งที่ ≥ 100 ฉบับ) · paper ไม่อธิบายว่าแปลง rating ของบทวิเคราะห์เป็นสัญญาณซื้ออย่างไร · ในภาคผนวก Caixin มี Sharpe 3.816 และ CR 12.897 ซึ่งทำให้ "runner-up" ของ CR ต่างจากที่ระบุใน Table 2 | fact / open question | pdf p. 7, 11, 13 Table 5 |
| 15 | สัดส่วน entity ต่อ triple ราว 31.7 ต่อ 1 (305,360 vs 9,625) ซึ่งแปลกสำหรับ graph · paper ไม่อธิบายว่านับ entity อย่างไร | open question | pdf p. 1–2 |
| 16 | ผู้เขียนสรุปว่า FinKario-RAG เป็นแนวทางชั้นนำของการลงทุนเชิงปริมาณด้วย LLM และเป็นงานแรกที่เทียบกับกลยุทธ์ของสถาบันจริง | interpretation (ของผู้เขียน) | pdf p. 7, 9 |

เลขหน้า: ไม่มีเลขพิมพ์บนหน้า ใช้ pdf page (1–14)

claim 7 และ 13 คำนวณด้วยสคริปต์ Python จากค่าใน Table 2 และ 4: ค่าเฉลี่ย ACC ของ FinLLM 5 ตัว = 0.489 (0.581/0.489 − 1 = 18.81%) · ค่าเฉลี่ยสถาบัน 10 แห่ง = 0.4933 (17.78%) · ค่าเฉลี่ยวิธีค้น 2 แบบ = 0.454 (ส่วนต่าง 0.127, สัมพัทธ์ 27.97%) · Vanilla RAG SR 1 − 0.758/4.926 = 84.6% · LightRAG เทียบ Vanilla RAG: ARR +117.8% SR +73.2%
ตรวจตัวเลข "runner-up" ใน pdf p. 2 ได้ตรง: SR 4.926/3.115 − 1 = 58.14% · ARR 2.633/2.012 − 1 = 30.86% · ACC 0.581/0.575 − 1 = 1.04%

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** บทวิเคราะห์หุ้นจีนจาก East Money · ราคาจาก Tushare · ดัชนีและ industry จาก Wind (pdf p. 6)
- **universe:** หุ้นที่มีบทวิเคราะห์ในช่วงนั้น paper ไม่ระบุจำนวนหุ้น
- **ช่วงเวลา:** 2024-08-28 ถึง 2025-03-07 ราว 6 เดือน ไม่มีการแบ่ง in-sample / out-of-sample (pdf p. 6)
- **signal:** LLM ทำนายขึ้น/ลงของสัปดาห์ถัดไปจาก subgraph ของ FinKario (pdf p. 6)
- **พอร์ต:** long-only ซื้อราคาปิดวัน t+1 ขายวันทำการสุดท้ายของสัปดาห์ถัดไป ไม่ระบุการถ่วงน้ำหนัก (pdf p. 6)
- **ค่าธรรมเนียม:** ไม่ได้กล่าวถึง
- **baseline:** ดัชนี 4 ตัว · LLM ทั่วไป 2 ตัว · RAG ด้วย GPT-4o-mini · FinLLM 5 ตัว · บริษัทหลักทรัพย์ 10 แห่ง (pdf p. 6–7)

## ใช้กับงานเราอย่างไร
- เป็น paper แรกใน vault ที่ทำ backtest จากสัญญาณของ graph RAG + LLM เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ดู [[retrieval-augmented-generation]] และ [[look-ahead-bias]]
- **ตัวอย่างของสิ่งที่โปรโตคอล v1 ออกแบบมากันไว้:** ช่วงทดสอบสั้นช่วงเดียว ไม่มีค่าธรรมเนียม ไม่มี significance test ไม่แยก in-sample/out-of-sample และให้ LLM ทำนายข้อมูลในอดีต (กติกาข้อ 5 ของ pack quant) (interpretation ของเรา)
- **ส่วนที่อาจใช้ได้:** แนวคิด event graph ที่มี timestamp ต่อ triple (claim 2) เข้ากับแนว point-in-time ของ [[rasmussen-2025-zep-graphiti]] แต่ paper ไม่ได้แยกวันเผยแพร่ของบทวิเคราะห์กับวันที่ใช้ตัดสินใจอย่างชัดเจน
- ต่างจากงานเรา: เป็นการทำนายทิศทางหุ้นรายตัว (long-only) ไม่ใช่การเลือกคู่หรือ spread · graph สร้างด้วย LLM ใหญ่ ซึ่งขอบเขตของ H-004 ไม่ใช้

## Open questions
- ผลยังเหลือเท่าไรถ้าหักค่าธรรมเนียม ปรับ beta ของ sector และทดสอบช่วงอื่นที่ไม่มี rally ของหุ้นเทคโนโลยี (claim 9–10)
- LLM ทุกตัวใน paper มี knowledge cutoff เมื่อไร (claim 11)
- ค่าใน Table 3 กับเนื้อความไม่ตรงกัน ค่าไหนถูก (claim 12)
- สัญญาณของบริษัทหลักทรัพย์สร้างจาก rating อย่างไร (claim 14)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[li-2025-finkario-explained]]
- paper: [[guo-2025-lightrag]] (ใช้เป็น baseline ใน ablation) · [[rasmussen-2025-zep-graphiti]] · [[barry-2025-graphrag-finance]] · [[lee-2026-stock-kg-reasoning]]
- hypothesis: [[H-004]]
