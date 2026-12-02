---
type: paper
citekey: ramos-requena-2020-pair-formation
title: "Some Notes on the Formation of a Pair in Pairs Trading"
authors: ["José Pedro Ramos-Requena", "Juan Evangelista Trinidad-Segovia", "Miguel Ángel Sánchez-Granero"]
year: 2020
journal: "Mathematics"
volume: 8
issue: 3
pages: "348"
doi: "10.3390/math8030348"
url: "https://doi.org/10.3390/math8030348"
working_paper: ""
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เทียบ 6 วิธีคำนวณ hedge ratio b (EW 1:1, volatility, L1 distance, return regression, price cointegration, min Hurst) บนชุดคู่เดียวกันของหุ้น Nasdaq 100 Tech 36 ตัว สองช่วงวิกฤต (1999–2003, 2007–2012) · ช่วง 1999–2003 วิธีประมาณ b ชนะ EW 75–83% แต่ช่วง 2007–2012 EW ใกล้เคียงหรือชนะ (เช่น ตาราง cointegration selection EW ชนะทุก N) · มี survivorship bias ชัดเจนและไม่ระบุอัตราต้นทุนหรือความยาว window"
model: "Gemini 4 Neon"
tags: [paper, statistical-arbitrage, pairs-trading, hedge-ratio]
created: 2026-12-02
---

# Some Notes on the Formation of a Pair in Pairs Trading

> อ่านจากฉบับตีพิมพ์เต็ม (`raw/pdf/ramos-requena-2020-pair-formation.pdf` · 17 หน้า · Gold Open Access จาก MDPI *Mathematics* 2020, 8(3), 348 · sha256 `8ba16ee4c10d`)
> · **basis: fulltext** เลขหน้าในโน้ตตรงกับเลขหน้า 1–17 ของบทความตีพิมพ์

## สรุป 3 บรรทัด
- เสนอการปรับขนาดขาเทรดด้วยตัวประกอบ `b` แบบคง gross exposure รวมเท่ากับ `T` คือซื้อ `1/(b+1)·T` ในหุ้น A และขายชอร์ต `b/(b+1)·T` ในหุ้น B แล้วเทียบ 6 วิธีคำนวณ `b` (Equal Weight 1:1 · Volatility · L1 Minimal Distance · Correlation/OLS ผลตอบแทน · Cointegration/OLS log ราคา · Lowest Hurst Exponent) บนชุดคู่เดียวกัน 24 กรณี (4 วิธีเลือกคู่ × 10/20/30 คู่ × 2 ช่วง) (p. 5, 8)
- ตลอด 24 กรณี Correlation ชนะ EW ด้าน Sharpe 67% · Cointegration, Minimal Distance และ Lowest Hurst ชนะวิธีละ 58% · Volatility ชนะ 50% — แต่ผลแยกตามยุคชัดเจน: ช่วง dot-com 1999–2003 วิธีประมาณ `b` ชนะ EW 75–83% ส่วนช่วง 2007–2012 EW ทำได้ใกล้เคียงหรือดีกว่า (เช่น Table A8 ที่เลือกคู่ด้วย cointegration, EW ชนะทุกวิธีในทุก N = 10/20/30) (p. 8–9, 14)
- หลักฐานมีข้อจำกัดร้ายแรงสำหรับการใช้งานจริง: universe 36 หุ้น Nasdaq 100 Tech มี survivorship bias ชัดเจน (มี FB, GOOG, GOOGL, AVGO, BIDU, VRSK ซึ่งเข้าตลาดหลัง 1999–2003) เลือกเฉพาะสองช่วงวิกฤต ไม่ระบุอัตราต้นทุน ความยาว moving window หรือ lag การเทรด และไม่มี significance test (p. 4–5, 10)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | โครงสร้างสัดส่วนเงินลงทุนของคู่ AB: ซื้อ `1/(b+1)·T` ในหุ้น A และขาย `b/(b+1)·T` ในหุ้น B (หรือกลับข้างเมื่อขายคู่) ทำให้ขนาดเงินรวมสองขาคงที่เท่ากับ `T` ไม่ว่า `b` จะเป็นเท่าไร · โดย `p_X(t) = log P_X(t) − log P_X(0)` | fact | p. 5 |
| 2 | เทียบ 6 วิธีคำนวณ `b`: (1) Equal Weight `b = 1`, (2) Volatility `std(r_A)/std(r_B)`, (3) Minimal Distance `argmin Σ|p_A − b p_B|`, (4) Correlation regression `r_A = b r_B`, (5) Cointegration regression `p_A = b p_B`, (6) Lowest Hurst `argmin H(p_A − b p_B)` ด้วย GHE (q = 1) | fact | p. 4–5 |
| 3 | กรอบ backtest: formation 1 ปี เทรด 6 เดือน · เลือกคู่ด้วย 4 วิธี (Distance, Spearman correlation, OLS cointegration + ADF, Lowest Hurst) จำนวนพอร์ต N = 10, 20, 30 คู่ · กฎเทรดเปิดเมื่อ `s > m + σ` (ขาย) หรือ `s < m − σ` (ซื้อ) ปิดเมื่อตัด `m` หรือ stop-loss ที่ `±2σ` | fact | p. 3–4, 8 |
| 4 | ทดสอบบนหุ้น Nasdaq 100 กลุ่มเทคโนโลยี 36 ตัว (Table A1) เฉพาะสองช่วงคือ ม.ค. 1999 – ธ.ค. 2003 (dot-com crash) และ ม.ค. 2007 – ธ.ค. 2012 (subprime crisis) โดยเลือกช่วงนี้จากงานก่อนหน้าของผู้เขียนที่พบว่า Nasdaq 100 ทำกำไรได้เฉพาะช่วงผันผวนสูง | fact | p. 2, 5, 10 Table A1 |
| 5 | รวม 24 กรณี (ด้าน Sharpe): EW ติด 3 อันดับแย่สุด 58% (14/24) · Correlation ชนะ EW 67%, Minimal Distance / Cointegration / Lowest Hurst ชนะ 58%, Volatility ชนะ 50% | fact | p. 8–9 |
| 6 | เฉพาะช่วง 1999–2003 (12 กรณี): EW ติด 3 อันดับแย่สุด 83% (10/12) · Minimal Distance, Correlation และ Cointegration ชนะ EW 83%, Lowest Hurst 75%, Volatility 58% | fact | p. 9 |
| 7 | เฉพาะช่วง 2007–2012 (12 กรณี): ผู้เขียนระบุเองว่า EW ทำได้ดีขึ้นมากและได้ผลใกล้เคียงหรือดีกว่าวิธีอื่นเล็กน้อย · ใน Table A8 (เลือกคู่ด้วย cointegration) EW ได้ Sharpe 0.30 / 0.48 / 0.75 (N = 10/20/30) ชนะ Cointegration `b` ที่ได้ −0.19 / −0.19 / 0.00 ทุกขนาดพอร์ต | fact | p. 9, 14 Table A8 |
| 8 | Sensitivity analysis เปลี่ยนเกณฑ์เปิด `k ∈ {1, 1.5, 2}` (Hurst selection, 20 คู่, 1999–2003): Lowest Hurst ได้ Sharpe 0.70 / 0.51 / 0.57 และ Cointegration `b` ได้ 0.39 / 0.60 / 0.59 ขณะที่ EW ได้ −0.28 / 0.38 / 0.21 | fact | p. 8, 11 Table A2 |
| 9 | ผู้เขียนสรุปว่าการคำนวณ `b` ที่เหมาะสมช่วยยกระดับผลตอบแทนของทุกวิธีเลือกคู่เหนือ EW โดยเฉพาะในยุค 1999–2003 และเสนอว่าควรวิจัยต่อเรื่องการจับคู่วิธีเลือกคู่กับวิธีคำนวณ `b` | interpretation (ของผู้เขียน) | p. 1, 9 |
| 10 | ความน่าเชื่อถือของผลทดสอบต่ำมากจากความลำเอียง 3 ด้าน: (ก) **Survivorship bias** ใน Table A1 (p. 10) มีหุ้นที่ยังไม่เข้าตลาดในช่วง 1999–2003 หรือ 2007–2012 (เช่น FB, GOOG, GOOGL, AVGO, BIDU, VRSK) และมี GOOG คู่กับ GOOGL (ข) **Selection bias ของช่วงเวลา** เลือกเฉพาะสองช่วงวิกฤตที่รู้ล่วงหน้าว่าตลาดนี้ทำกำไรได้ (p. 5) (ค) **ไม่รายงานพารามิเตอร์สำคัญ** ทั้งอัตราต้นทุน ความยาว moving window ของ `m, σ`, เวลาส่งคำสั่ง และไม่มี significance test | interpretation (ของเรา) | p. 4–5, 10–15 |
| 11 | จุดผิดพลาดในตัวบทความตีพิมพ์: (ก) หน้า 8–9 เขียนว่า "three (out of seven) worst results" ทั้งที่วิธีคำนวณ `b` มีเพียง **6 วิธี** (Section 3 p. 5 และ Tables A2–A10) (ข) หน้า 4 นิยามตัวแปรสลับกันโดยเขียนว่า `s` เป็น moving SD ของ `m` ทั้งที่สูตรใช้ `s` แทนค่า spread และ `σ` แทน SD (ค) สะกด "Minimal distancie" ซ้ำในหลายตาราง | interpretation (ของเรา) | p. 4–5, 8–9, 11–15 |
| 12 | สิ่งที่ใช้ได้จริงกับ [[H-001]]: (ก) รูปแบบการแปลง `b` เป็นน้ำหนัก `1/(b+1)` และ `b/(b+1)` ซึ่งแก้ปัญหาฐานเงินทุนไม่เท่ากันใน [[rad-2016-pairs-trading]] ได้ตรงจุด (ข) การทดสอบหลายวิธีประมาณ `b` บน **ชุดคู่เดียวกัน** (ค) รายชื่อตัวเลือก `b` ที่ง่ายและไม่ต้องจูนเยอะ เช่น Volatility parity (`std(r_A)/std(r_B)`), return regression (`r_A = b r_B`) และ log-price regression (`p_A = b p_B`) | interpretation (ของเรา) | p. 5, 8 |

เลขหน้า: ตรงกับเลขหน้าพิมพ์ 1–17 ของบทความตีพิมพ์ (*Mathematics* 2020, 8, 348) = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูลและ universe:** หุ้นกลุ่มเทคโนโลยีใน Nasdaq 100 จำนวน 36 ตัวตาม Table A1 (p. 5, 10 — ไม่ระบุแหล่งราคา ไม่ใช่ point-in-time มีหุ้นเข้าตลาดทีหลังรวมอยู่)
- **ช่วงเวลา:** 2 ช่วงแยกกันคือ ม.ค. 1999 – ธ.ค. 2003 และ ม.ค. 2007 – ธ.ค. 2012 (p. 5) · formation 1 ปี, execution 6 เดือน (p. 4 · ไม่ระบุว่าซ้อนพอร์ตหรือต่อกันทีละ 6 เดือน)
- **การเลือกคู่:** 4 วิธี (Distance ESD, Spearman correlation, OLS cointegration + ADF, Lowest Hurst GHE) เลือก N = 10, 20, 30 คู่ (p. 2–4, 8)
- **hedge ratio `b`:** 6 วิธี (EW `b=1`, Volatility, L1 Minimal Distance, Return regression, Log-price regression, Lowest Hurst) แปลงเป็นน้ำหนัก `1/(b+1)` และ `b/(b+1)` (p. 5)
- **สัญญาณ:** เปิดเมื่อ spread `s` ห่างจาก moving average `m` เกิน `±kσ` (หลัก `k=1`) ปิดเมื่อกลับข้าม `m` หรือ stop-loss ที่ `±2kσ` (p. 4, 8 · ไม่ระบุความยาว window ของ `m, σ` และไม่ระบุ lag การเทรด)
- **ต้นทุน:** ตารางรายงาน `%Profit TC` (profitability with transaction costs) แต่ **ไม่ระบุอัตราค่าธรรมเนียม/slippage** ในเนื้อความ (p. 11–15)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-001]] ใน [[statarb-research]] โดยตรงในแง่ **โครงสร้างการทดลอง**:
  - แก้ข้อบกพร่องสองข้อที่พบใน [[rad-2016-pairs-trading]] คือ (1) เทียบวิธีประมาณ `b` กับ `1:1` บน **ชุดคู่เดียวกัน** และ (2) ปรับสัดส่วนสองขาเป็น `1/(b+1)` และ `b/(b+1)` เพื่อให้ gross exposure คงที่
  - ให้ตัวเลือกวิธีประมาณ `b` นอกเหนือจาก OLS บนราคา ได้แก่ **return regression (`r_A = b r_B`)** และ **volatility parity (`std(r_A)/std(r_B)`)** ซึ่งน่าสนใจมากเพราะในตารางของ paper เอง return regression (Correlation) ชนะ EW บ่อยที่สุดในภาพรวม (67%) และเป็นวิธีที่ไม่มีปัญหา spurious regression บนระดับราคา
- แต่ **ตัวเลขผล backtest ของ paper ใช้เป็นหลักฐานยืนยัน H-001 ไม่ได้** เพราะมี survivorship bias, cherry-pick ช่วงวิกฤต, ไม่บอกอัตราต้นทุน และแม้ในตารางของผู้เขียนเอง EW ก็ชนะ Cointegration `b` ชัดเจนในช่วง 2007–2012 (Table A8 p. 14)

## Open questions
- เหตุใดใน Table A8 (2007–2012, เลือกคู่ด้วย cointegration) ค่า `b` จาก Cointegration กลับแพ้ EW ทุกขนาดพอร์ต (−0.19/−0.19/0.00 เทียบ 0.30/0.48/0.75) — เป็นเพราะ `b` จาก OLS ระดับราคาช่วง formation 1 ปีไม่เสถียรเมื่อผ่านเข้าช่วงเทรด 6 เดือนหรือไม่
- การใช้ regression ผ่านจุดกำเนิด (`p_A = b p_B` ไม่มี intercept เพราะปรับฐาน `p_X(0) = 0`) ทำให้ค่า `b` ไวต่อราคาวันแรก (`t = 0`) แค่ไหน

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]] · [[look-ahead-bias]]
- บทความ: [[ramos-requena-2020-pair-formation-explained]]
- hypothesis: [[H-001]]
