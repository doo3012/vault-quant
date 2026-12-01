---
type: paper
citekey: avellaneda-2010-statistical-arbitrage
title: "Statistical Arbitrage in the U.S. Equities Market"
authors: ["Marco Avellaneda", "Jeong-Hyun Lee"]
year: 2010
journal: "Quantitative Finance"
volume: 10
issue: 7
pages: "761-782"
doi: "10.1080/14697680903124632"
url: "https://doi.org/10.1080/14697680903124632"
working_paper: "Working paper dated June 30, 2008 · NYU Courant PDF · SSRN 10.2139/ssrn.1153505"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "generalized pairs trading ในหุ้นสหรัฐ: hedge แต่ละหุ้นด้วย β จาก regression บน sector ETF หรือ PCA factors แล้วเทรด residual แบบ OU ด้วย s-score · หลังต้นทุน PCA Sharpe 1.44 (1997–2007) แต่เหลือ 0.9 ช่วง 2003–2007 · ไม่ได้เทียบ β hedge กับ spread 1:1"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, pairs-trading]
created: 2026-12-01
---

# Statistical Arbitrage in the U.S. Equities Market

> อ่านจากฉบับ working paper ลงวันที่ June 30, 2008 (`raw/pdf/avellaneda-2010-statistical-arbitrage-wp.pdf` 45 หน้า sha256 `0d8b6b65d435…`) ที่ session `find-paper` ดาวน์โหลดจากคลังของ NYU Courant
> · **basis: working paper** ฉบับตีพิมพ์คือ *Quantitative Finance* 10(7), 761–782 (2010) ซึ่งเราไม่ได้อ่าน ตัวเลข วิธี และช่วงเวลาอาจต่างจากฉบับตีพิมพ์
> · ตาราง Sharpe ratio ส่วนใหญ่เป็นภาพ (Figure 14, 16, 19, 23, 27, 29, 31) ตัวเลขที่อ้างคัดจากเนื้อความและ caption เท่านั้น ไม่ได้อ่านค่าจากภาพ

## สรุป 3 บรรทัด
- ขยาย pairs trading เป็น "generalized pairs trading": หัก systematic return ของแต่ละหุ้นด้วย β จาก regression บน sector ETF หรือ PCA eigenportfolios แล้วเทรด residual ที่ถือว่าเป็น OU process ด้วย s-score (p. 2–3, 14–20)
- หลังต้นทุน 10 bps ต่อรอบ PCA ได้ Sharpe 1.44 ช่วง 1997–2007 แต่เหลือ 0.9 ช่วง 2003–2007 · ETF ได้ 1.1 ช่วง 1997–2007 และลดลงหลัง 2002 · ETF ที่ปรับด้วย volume ได้ 1.51 ช่วง 2003–2007 (p. 1)
- ผลดีขึ้นเมื่อจำนวน factor ที่อธิบาย variance ครึ่งหนึ่งมีน้อย และในเดือนสิงหาคม 2007 PCA ขาดทุนสูงสุด 5% เทียบกับ ETF 10% (p. 40, 43)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | หลังต้นทุน: PCA Sharpe 1.44 (1997–2007) · 0.9 (2003–2007) · ETF 1.1 (1997–2007) ลดลงหลัง 2002 · ETF ใช้ volume ("trading time") 1.51 (2003–2007) | fact | p. 1 |
| 2 | pairs model: ln(P_t/P_t0) = α(t − t0) + β ln(Q_t/Q_t0) + X_t โดย X_t เป็น residual ที่ stationary · เทรดโดย long 1 ดอลลาร์ใน P และ short β ดอลลาร์ใน Q เมื่อ X_t ต่ำ และกลับด้านเมื่อสูง | fact | p. 2 |
| 3 | generalized pairs trading: regress หุ้นแต่ละตัวกับ sector ETF ของมัน (β = Cov/Var) หรือกับ PCA eigenportfolios แล้วเทรด residual · เปิดสถานะคือซื้อหุ้น 1 ดอลลาร์และขาย ETF β ดอลลาร์ | fact | p. 2–3, 14, 20 |
| 4 | PCA ใช้ correlation matrix ของผลตอบแทนที่ standardize · น้ำหนัก eigenportfolio = v/σ · eigenportfolio แรกใกล้ market portfolio · eigenvector ถัดไปเรียงหุ้นใกล้กันตาม industry ("coherence") · PCA ไม่ลำเอียงไปทางหุ้นใหญ่เหมือน ETF | fact | p. 6–10, 14 |
| 5 | residual ถูก model เป็น Ornstein–Uhlenbeck ประมาณบน window 60 วัน · τ = 1/κ คือเวลาลักษณะของการกลับ · เลือกเฉพาะหุ้นที่ κ > 252/30 = 8.4 (กลับภายในครึ่ง window) | fact | p. 16–19 |
| 6 | เวลา τ ปี 2007 (วันทำการ): median 7.5 · 25% 4.9 · 75% 11 · ต่ำสุด 0.5 · สูงสุด 30 | fact | p. 19 Table 3 |
| 7 | s-score = (X − m)/σ_eq โดย σ_eq = σ/√(2κ) · เปิดเมื่อ ค่าสัมบูรณ์ของ s > 1.25 · ปิด short เมื่อ s < 0.75 · ปิด long เมื่อ s > −0.50 · ค่า cutoff เลือกจากการ simulate ช่วง 2000–2004 ด้วย ETF factors | fact | p. 19–20 |
| 8 | สมมติต้นทุน 5 bps ต่อการเทรด (10 bps ต่อรอบ) · ประมาณค่าและ rebalance ทุกวัน · เทรดที่ราคาปิดของวันนั้น · leverage 2+2 | fact | p. 4, 22–23, 40 |
| 9 | universe: หุ้นสหรัฐที่ market cap มากกว่า 1 พันล้าน USD ณ วันเทรด · ใช้ synthetic ETFs ย้อนไปถึง 1996 เพราะ ETF จริงส่วนใหญ่มีตั้งแต่ 2002 | fact | p. 4, 23, 26 |
| 10 | ETF จริงดีกว่า synthetic ETF · 15-PCA ชนะ ETF จริงหลัง 2002 · ETF จริงได้ Sharpe เฉลี่ย 0.6 ช่วง 2003–2007 | fact | p. 26–27 |
| 11 | PCA แบบจำนวน factor แปรผัน (55% ของ variance) แพ้ 15-PCA เล็กน้อย · ตัดที่ 75% ขาดทุนต่อเนื่องเพราะต้นทุนกิน residual ที่เหลือน้อย · ใช้ factor เดียวแบบ CAPM ได้ Sharpe แย่ | fact | p. 28, 34 |
| 12 | การปรับผลตอบแทนด้วย volume (trading time) ช่วย ETF strategies ชัดเจน แต่ช่วย PCA ได้ไม่มาก และทำให้ ETF สู้ PCA ได้ | fact | p. 37, 43 |
| 13 | ผู้เขียนตีความว่า stat arb แบบ mean reversion ทำได้ดีเมื่อ factor จำนวนน้อยอธิบาย variance ครึ่งหนึ่งได้ · จำนวนนั้นอยู่ราว 10–30 และแปรผกผันกับ VIX · และการขาดทุนสิงหาคม 2007 สอดคล้องกับทฤษฎี "unwinding" ของ Khandani & Lo (อ้างผ่าน paper นี้) | interpretation (ของผู้เขียน) | p. 40–43 |
| 14 | paper ไม่ได้เทียบการ hedge ด้วย β กับ spread 1:1 · ทุก strategy ใช้ β จาก regression จึงไม่ได้ตอบคำถามของ [[H-001]] โดยตรง แต่ให้วิธีประมาณ β และกฎเทรดที่ใช้เป็นแบบได้ | interpretation (ของเรา) | p. 2, 14, 20 |
| 15 | ความเสี่ยงต่อความน่าเชื่อถือของผล: cutoff ถูกเลือกจากช่วง 2000–2004 ซึ่งอยู่ในช่วง backtest เอง และการเทรดใช้ราคาปิดวันเดียวกับที่คำนวณสัญญาณ ซึ่งอาจมี look-ahead · Sharpe ที่รายงานจึงน่าจะสูงกว่าที่ทำได้จริง | interpretation (ของเรา) | p. 20, 22 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของ WP = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ราคาปิดรายวันที่ปรับเงินปันผล · volume รายวัน · ETF จริงตั้งแต่ 2002 และ synthetic cap-weighted sector indices 15 ตัวย้อนถึง 1996 (p. 4, 6, 23, 26)
- **universe:** หุ้นสหรัฐ market cap > 1 พันล้าน USD ณ วันเทรด (p. 4, 14)
- **factor:** (ก) sector ETF ตัวเดียวต่อหุ้น β = Cov/Var · (ข) PCA 15 eigenportfolios จาก correlation matrix ของผลตอบแทน (caption ของภาพประกอบระบุ window 1 ปี / 252 วัน p. 7, 31 · เนื้อความไม่ได้ระบุ window ของ correlation ที่ใช้เทรดชัดเจน) · (ค) PCA จำนวนแปรผันตาม % variance (p. 13–14, 26–34)
- **signal:** OU บน residual 60 วัน · ตัด κ ≤ 8.4 · s-score เปิด ±1.25 ปิด 0.75 / −0.50 · ปรับ mean ของ OU ให้ผลรวมทั้งตลาดเป็นศูนย์ (p. 19–20, 24)
- **พอร์ต:** bang-bang (ลงเต็มจำนวนเมื่อมีสัญญาณ) · leverage 2+2 · hedge beta ด้วย S&P 500 futures ในกรณี synthetic ETF (p. 23–24)
- **ต้นทุน:** 5 bps ต่อการเทรด · ไม่ได้รวมค่ายืมหุ้นแยก (p. 22–23)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-001]] ในโปรเจกต์ [[statarb-research]] โดยตรง: เป็นตัวอย่างของ pairs trading ที่ใช้ hedge ratio จาก regression ตลอด และให้ค่าตั้งต้นที่ใช้ร่างการทดสอบได้ (window 60 วัน, OU, s-score, κ filter)
- ต่างจากงานของเรา:
  - **hedge:** paper ใช้ β กับ ETF หรือ factor ไม่ใช่หุ้นคู่หนึ่งตัวต่อหนึ่งตัว และไม่มี baseline แบบ 1:1 ซึ่ง H-001 ต้องเพิ่มเอง
  - **การทดสอบ cointegration:** paper เรียก X ว่า "cointegration residual" แต่ตรวจด้วยความเร็วการกลับ (κ) และ goodness-of-fit ไม่ได้ใช้ ADF หรือ Johansen (p. 16, 19) ต่างจากแนวของ [[marupanthorn-statistical-arbitrage-2025]]
  - **ช่วงเวลา:** ข้อมูลจบปี 2007 และผลลดลงหลัง 2002 ต้องทดสอบใหม่กับช่วงหลัง
- PCA บนผลตอบแทนในที่นี้เป็นคนละอย่างกับ PCA บน holdings ใน [[gabaix-2025-asset-embeddings]] แต่ทั้งคู่ใช้ factor ที่สกัดจากข้อมูลแทน industry (interpretation ของเรา)

## Open questions
- ฉบับตีพิมพ์ 2010 ตัวเลขเปลี่ยนจาก WP 2008 หรือไม่ ต้องหาฉบับวารสาร
- Figure 10 วาดเส้นปิด short ที่ 0.5 แต่เนื้อความเลือก 0.75 (p. 20) ภาพเป็นแค่แผนภาพหรือสะท้อนค่าที่ใช้จริง
- ถ้าเลื่อนการเทรดไปวันถัดไปหลังสัญญาณ Sharpe ลดลงเท่าไร (เทียบกับที่ workshop ของ PopQuants อ้างว่า alpha ลดราวครึ่ง [[popquants-statistical-arbitrage-workshop-2026]] p. 36)
- β ที่ประมาณจาก window 60 วันเปลี่ยนเร็วแค่ไหน และต้นทุนการปรับ hedge ตาม β ใหม่ทุกวันรวมอยู่ใน 5 bps หรือไม่

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[mean-reversion]] · [[cointegration]] · [[look-ahead-bias]]
- บทความ: [[avellaneda-2010-statistical-arbitrage-explained]]
- hypothesis: [[H-001]]
