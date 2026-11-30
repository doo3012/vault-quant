---
type: source
id: popquants-statistical-arbitrage-workshop-2026
title: "PopQuants Complete Workshop 2026 - Foundations, Strategies 1-3, Word2Vec Explained (workshop slides)"
doc_type: other
authors: ["PopQuants"]
published:
url: ""
sha256: "6e726685e1896f1f89fd80822169f5d5146fcf846feb041fabc4b49ef5f731f8"
text_origin: ocr-llm
ocr_by: "tesseract 5.5.5 (tha+eng) p. 1–54 · claude-opus-5-5 อ่านซ้ำ p. 34–36, 50, 53"
locator: page
status: ingested
summary: "สไลด์ workshop 98 หน้า: จาก price discovery สู่ pairs trading (AMAT/LRCX), triangulated votes หลายคู่ และการเลือกคู่ด้วย 13F + Word2Vec พร้อมผล backtest ที่ผู้สอนรันเองแบบไม่มีการแบ่ง out-of-sample"
model: "claude-opus-5-5"
tags: [source, statistical-arbitrage, lecture-slides]
created: 2026-11-30
---

# PopQuants Complete Workshop 2026 - Foundations, Strategies 1-3, Word2Vec Explained

> สไลด์ workshop ภาษาไทย 98 หน้าของ PopQuants · ต้นฉบับ `raw/pdf/popquants_statistical_arbitrage.pdf` (คัดลอกเป็น `raw/sources/popquants-statistical-arbitrage-workshop-2026.pdf`)
> · ขอบเขตที่อ่าน: ทั้งเอกสาร p. 1–98 · เลขหน้าที่อ้างคือเลข PDF
> · **ข้อความมาจากสองแหล่ง:** p. 1–54 เป็นภาพไม่มีชั้นข้อความ จึง OCR ด้วย tesseract (ภาษาไทยเพี้ยนหลายจุด)
>   ส่วน p. 34–36, 50, 53 ที่เราอ้างตัวเลข ให้โมเดลอ่านซ้ำจากภาพแล้วเทียบตัวเลขกับ OCR (`pdf_ocr.py verify`) · p. 55–98 มีชั้นข้อความ
>   OCR อ่าน CAGR ใน p. 53 ผิดเป็น "2.8090" ภาพแสดง 2.34% · ทุกตัวเลขที่ไม่ตรงกันระหว่างสองฉบับเทียบกับภาพแล้ว ไม่มีตัวเลขค้างรอคนยืนยัน
> · **วันที่เผยแพร่ไม่ปรากฏ** ทั้งในสไลด์และ metadata ของ PDF จึงเว้น `published` ไว้ · ผล backtest ในสไลด์ใช้ข้อมูลถึง 19 Nov 2026 (p. 53, 97) เอกสารจึงเผยแพร่ไม่ก่อนวันนั้น
> · p. 41–46 ซ้ำกับ p. 19–24 ทุกตัวอักษร (ตรวจด้วยสคริปต์เทียบข้อความรายหน้า)
> · สไลด์อ้าง "บทความ Triangulated" เป็นที่มาของเกณฑ์และตัวเลขหลายข้อ แต่ไม่ได้ให้ชื่อผู้เขียนหรือ DOI ยังไม่ได้ตรวจด้วย `find-paper`
>   ตัวเลขของบทความนั้นในโน้ตนี้ เราอ้างผ่านสไลด์นี้เท่านั้น

## สรุป 3 บรรทัด
- ผู้สอนเริ่มจากกลไกการเกิดราคาและแยก temporary dislocation ออกจาก fundamental repricing เพื่อบอกว่า mean reversion ไม่ใช่สิ่งแน่นอน (p. 1–17 (OCR))
- สร้างกลยุทธ์สามขั้น: pairs หนึ่งคู่ (AMAT/LRCX) → รวมเสียงจากหลายคู่ (triangulation) → เลือกคู่จากการถือหุ้นร่วมใน 13F ด้วย Word2Vec (p. 47–98)
- มีผล backtest ที่ผู้สอนรันเองและตัวเลขจากบทความที่อ้าง แต่ไม่มีการแบ่ง in-sample / out-of-sample และไม่รายงานจำนวนครั้งที่ลอง (p. 53, 97)

## Claim table
| # | Claim | ประเภท | ที่มา (หน้า / หัวข้อ / นาที) |
|---|---|---|---|
| 1 | ราคาตกได้ทั้งจากแรงขายชั่วคราว (ถูกถอนเงิน, rebalance, สภาพคล่องบาง) และจากพื้นฐานเปลี่ยน ผู้สอนเน้นว่าเหตุผลที่ราคาจะกลับมาต่างกัน และ spread อาจไปสู่ equilibrium ใหม่แทนที่จะกลับ | interpretation (ผู้เขียน) | p. 10–11, 17, 37 (OCR) |
| 2 | ก่อนเทรดต้องตอบสามข้อ: มีเหตุผลทางเศรษฐกิจที่ทำให้สัมพันธ์กันไหม · ทำไมควรกลับมา · หลังหัก fee, slippage, borrow cost แล้วยังกำไรไหม · และขั้นทดสอบคือ economic rationale → ข้อมูลที่รู้ได้จริงในเวลานั้น → out-of-sample → execution ที่สมจริง | interpretation (ผู้เขียน) | p. 18, 39 (OCR) |
| 3 | spread ของคู่หุ้นคือ ln P_A − ln P_B จากราคาปรับ corporate actions แบบ 1:1 สไลด์ระบุเองว่าไม่มี hedge ratio จาก regression และอาจ neutralize ความเสี่ยงได้ไม่ครบ · สัญญาณคือ z-score เทียบ rolling mean และ rolling std | fact | p. 50 (OCR: claude-opus-5-5), p. 51 (OCR) |
| 4 | triangulation: คู่ที่มี z ให้ vote +z กับหุ้นตัวแรกและ −z กับตัวที่สอง แล้วรวมต่อหุ้นเป็น Signal (ค่าเฉลี่ยถ่วงน้ำหนัก) · Depth (จำนวนคู่ที่ให้เสียง) · Consistency (ค่าสัมบูรณ์ของค่าเฉลี่ยเครื่องหมาย vote) | fact | p. 33 (OCR), p. 34 (OCR: claude-opus-5-5), p. 58–59 |
| 5 | ตามที่สไลด์สรุปจากบทความ Triangulated: กรอง Depth ≥ 4 และ Consistency > 0.5 · long 25 ตัวที่ถูกสุด short 25 ตัวที่แพงสุด หุ้นละ 2% ของ gross exposure · dollar-neutral และ rebuild ทุกวัน · บทความใช้ Sharpe-weighted votes | fact | p. 34–35 (OCR: claude-opus-5-5) |
| 6 | สไลด์รายงาน Sharpe ของ backtest แบบ stateless ในบทความ Triangulated: gross 2.41 · net 2bp 1.94 · net 5bp 1.24 และว่าเมื่อเลื่อนการเทรดออกไปหนึ่งวัน alpha ลดลงราวครึ่งหนึ่ง สไลด์ระบุว่าเป็นตัวเลขที่ผู้เขียนบทความรายงาน ไม่ใช่ผล replication | fact | p. 36 (OCR: claude-opus-5-5), p. 39 (OCR) |
| 7 | Strategy 1 (AMAT/LRCX) ผู้สอนรันบน uSMART ช่วง 20 Feb 2024 – 19 Nov 2026 (692 trading days): Total Return +6.54% · Sharpe (rf=0) 0.343 · Max Drawdown −14.14% · CAGR 2.34% · Annualized Volatility 7.55% · Sortino 0.352 · Calmar 0.165 | fact | p. 53 (OCR: claude-opus-5-5) |
| 8 | Strategy 2 ใช้ 4 หุ้น (AMAT, LRCX, KLAC, TER) 6 คู่ที่กำหนดก่อนทดสอบ · กรอง Depth ≥ 2 และ Consistency > 0.5 · 50% long + 50% short ถ้าไม่มีหุ้นผ่านให้ถือเงินสด · position วันนี้ = target เมื่อวาน · ต้นทุน 5 bps × turnover ยังไม่รวม borrow fee, financing, dividends, slippage | fact | p. 55–61 |
| 9 | Strategy 3: แปลงพอร์ต 13F แต่ละรายงานเป็น "ประโยค" ของรหัส CUSIP เรียงตาม Active Tilt แล้วฝึก Word2Vec ใหม่จากศูนย์ทุกไตรมาสด้วย Gensim (vector_size=48, window=12, min_count=3, sg=1, epochs=12, negative=6, seed=42) จากนั้นเลือกคู่ด้วย cosine similarity และ mutual top-K | fact | p. 70–72, 77–80, 89 |
| 10 | การกัน look-ahead ของ 13F: สไลด์ระบุว่า 13F ต้องยื่นภายใน 45 วันหลังสิ้นไตรมาส และโค้ดเริ่มใช้โมเดลของแต่ละงวดที่ quarter-end + 46 calendar days · การตัดสินใจใช้ราคาปิดวัน t แล้วรับผลตอบแทนวัน t+1 | fact | p. 27 (OCR), p. 79, 95 |
| 11 | จำนวนพอร์ตที่ผ่านการคัด: 7,079 (งวด 2025-09-30) และ 7,914 (งวด 2026-06-30) · คู่ที่ผ่าน: AMAT–LRCX, LRCX–KLAC (งวดแรก) และ AMAT–LRCX, AMAT–KLAC, LRCX–KLAC (งวดหลัง) | fact | p. 66, 90 |
| 12 | ผลปี 2026 (2 Jan – 19 Nov 2026, 223 วัน) ตามสไลด์: Strategy 1 +8.50% Sharpe 1.238 · Strategy 2 +8.01% Sharpe 0.488 · Strategy 3 +21.20% Sharpe 1.611 (vol 14.11%, Max Drawdown −4.78%) · Equal-weight Benchmark +14.59% Sharpe 0.566 · สไลด์ระบุว่าเป็นผลทดลองเบื้องต้น ไม่ใช่การซื้อขายจริง | fact | p. 97 |
| 13 | ผลใน claim 12 เป็นช่วงเดียว 223 วัน ไม่มีการแบ่ง in-sample / out-of-sample ไม่รายงานจำนวน variant ที่ลอง และไม่บอกว่า benchmark คือ equal-weight ของหุ้นชุดไหน · Strategy 1 และ 2 ได้ total return ต่ำกว่า benchmark ในช่วงเดียวกัน · จึงยังสรุปไม่ได้ว่ามี edge | interpretation (เรา) | p. 97–98 |
| 14 | ผู้สอนเตือนเองว่าพอร์ตหุ้นไม่มีลำดับแบบประโยค ผลของ Word2Vec จึงขึ้นกับวิธีเรียง (Active Tilt) และขนาด window และเสนอให้ลองสลับลำดับหรือใช้ co-holdings matrix เทียบ · และว่า backtest ยังไม่พิสูจน์ว่า Word2Vec เพิ่มกำไรจนกว่าจะเทียบกับ baseline และตรวจเสถียรภาพการฝึก | interpretation (ผู้เขียน) | p. 78, 82, 98 |
| 15 | ตัวเลข Strategy 1 ใน p. 53 (2024–2026, Sharpe 0.343) และ p. 97 (เฉพาะ 2026, Sharpe 1.238) มาจากช่วงเวลาต่างกัน สไลด์ไม่ได้อธิบายว่าเป็นการรันแบบเดียวกันหรือไม่ และ "Net Return*" ใน p. 97 มีดอกจันแต่ไม่มีเชิงอรรถในข้อความที่สกัดได้ | open question | p. 53, 97 |

## ขัดหรือเสริมกับเอกสารอื่น
- ต่างจาก [[marupanthorn-statistical-arbitrage-2025]]: เอกสารนั้นนิยาม spread ด้วย hedge ratio β และให้ตรวจด้วย ADF / Johansen (p. 11, 16–18 ของเอกสารนั้น)
  ส่วนเอกสารนี้ใช้ spread 1:1 กับ rolling z-score และไม่มีการทดสอบ cointegration ใดๆ ในข้อความที่สกัดได้ (claim 3) แต่ให้น้ำหนักกับเหตุผลทางเศรษฐกิจก่อนสถิติแทน (claim 2)
- [[marupanthorn-statistical-arbitrage-2025]] ไม่มีผล backtest เอกสารนี้เป็น source แรกใน vault ที่มีตัวเลข backtest แต่เป็นตัวเลขที่ผู้สอนรายงาน ไม่ใช่ trial ของ vault

## Open questions
- บทความ "Triangulated Statistical Arbitrage" ที่สไลด์อ้างคือ paper ใด ต้องตรวจด้วย `find-paper` ก่อนอ้างตรง (บทความเต็มใช้ 50 หุ้นตาม p. 60)
- ต้นทุน 5 bps ต่อ turnover ครอบคลุม short borrow ของหุ้น US จริงแค่ไหน สไลด์บอกเองว่ายังไม่รวม (p. 61)
- universe ของ Strategy 3 ในปี 2026 มีกี่หุ้น คู่ที่ผ่าน (claim 11) มีแค่หุ้น semiconductor equipment สามตัว สะท้อนว่า universe ถูกจำกัดไว้ก่อนหรือไม่
  (เพิ่มเติม 2026-11-30: [[popquants-13f-word2vec-strategy3-2026]] p. 18 ระบุว่าโค้ดสอน Strategy 3 ใช้ universe 4 หุ้น แต่ไม่ได้ยืนยันว่าเป็นโค้ดที่ให้ผลใน p. 97)
- ไฟล์อีกชิ้น `popquants_statistical_arbitrage_strategy3.pdf` น่าจะเป็นรายละเอียดของ Strategy 3 ยังไม่ได้ ingest

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[mean-reversion]] · [[cointegration]] · [[asset-embeddings]] · [[look-ahead-bias]]
- บทความ: [[popquants-statistical-arbitrage-workshop-2026-explained]]
