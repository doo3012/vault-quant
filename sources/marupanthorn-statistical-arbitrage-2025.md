---
type: source
id: marupanthorn-statistical-arbitrage-2025
title: "Statistical Arbitrage - Financial Mathematics Approach (lecture slides)"
doc_type: other
authors: ["Pasin Marupanthorn"]
published: 2025-10-04
url: ""
sha256: "ac0d83e08095dba0979479cf51925af27a934f0046982febf1b54ce0a41da957"
text_origin: text-layer
ocr_by: ""
locator: page
status: ingested
summary: "สไลด์บรรยาย StatArb 71 หน้า: นิยาม spread ที่ stationary, เครื่องมือทดสอบ (ADF, Johansen, Shapiro–Wilk, half-life, mean crossing) และกรณีศึกษา latency · cash-and-carry · funding rate · crack spread ไม่มีผล backtest"
model: "claude-opus-5-5 · Gemini 4 Carbon"
tags: [source, statistical-arbitrage, lecture-slides]
created: 2026-11-30
---

# Statistical Arbitrage - Financial Mathematics Approach

> สไลด์บรรยาย (LaTeX Beamer) 71 หน้า ของ Pasin Marupanthorn · ต้นฉบับใน `raw/pdf/bootcamp_statistical_arbitrage.pdf` (คัดลอกเป็น `raw/sources/marupanthorn-statistical-arbitrage-2025.pdf`)
> · ขอบเขตที่อ่าน: ทั้งเอกสาร p. 1–71 · เลขหน้าที่อ้างคือเลข PDF
> · `published` ใช้วันที่บนสไลด์ปก "4 October 2025" (p. 1) ส่วน metadata ของ PDF ระบุ CreationDate 2026-08-02 ซึ่งน่าจะเป็นวันที่ compile ไฟล์ใหม่
> · p. 14–15 ไม่มีชั้นข้อความ เราดูจากภาพ: เป็นกราฟ error series พร้อมแถบ VaR และ histogram ด้านข้าง ชุดแรกแกว่งรอบศูนย์ ชุดที่สองเคลื่อนห่างออกไปมาก
>   ไม่ได้คัดตัวเลขจากภาพ · หน้าภาพอื่น (p. 5, 38–39, 41, 43, 48, 56, 62, 69) อ่านได้เฉพาะชื่อภาพ ไม่ได้อ่านรายละเอียดในภาพ

## สรุป 3 บรรทัด
- ผู้บรรยายนิยาม StatArb ว่าเป็นการสร้างพอร์ตที่มูลค่ารวมเป็น spread แบบ stationary แล้วเทรดเมื่อ spread เบี่ยงจากค่าเฉลี่ย (p. 10–12)
- ให้ชุดเครื่องมือตรวจ spread: ADF · Johansen · Shapiro–Wilk · จำนวนครั้งที่ตัดค่าเฉลี่ย · half-life ของ OU (p. 16–21) และแบ่งประเภท StatArb ตาม 5 มิติ (p. 24–28)
- กรณีศึกษา 4 แบบ (latency, cash-and-carry, funding rate, crack spread) อธิบายเป็นกลไกและสูตร ไม่มีผล backtest ต้นทุน หรือช่วงทดสอบในข้อความของสไลด์ (p. 44–71)

## Claim table
| # | Claim | ประเภท | ที่มา (หน้า / หัวข้อ / นาที) |
|---|---|---|---|
| 1 | StatArb คือกลยุทธ์ quant ที่ใช้วิธีสถิติและ econometrics หากำไรจาก pricing inefficiency ระหว่างสินทรัพย์ มักอาศัยความสัมพันธ์แบบ mean-reverting ระหว่างคู่หรือกลุ่มหลักทรัพย์ และกำไรมาจากการที่ราคาเบี่ยงจาก statistical equilibrium ชั่วคราว | fact | p. 10 |
| 2 | รูปทั่วไปคือ ∑ F_i(X_i(t)) = ε_t โดย ε_t เป็น stationary process · กรณีสองสินทรัพย์เขียนเป็น Y_t − βX_t = ε_t โดย β คือ hedge ratio | fact | p. 11–12 |
| 3 | mean-reverting process แบบ discrete เขียนเป็น x_{t+1} = α + βx_t + ε_t โดย 0 < β < 1 · OU process เป็นรูป continuous-time และ AR เป็นรูป discrete-time | fact | p. 8 |
| 4 | เครื่องมือตรวจ spread ที่สไลด์ให้: ADF (H0 = มี unit root), Johansen trace test (H0 = มี cointegration ไม่เกิน r ความสัมพันธ์), Shapiro–Wilk (H0 = แจกแจงปกติ) ใช้รองรับการตั้ง threshold เข้าออกตาม standard deviation | fact | p. 16–18 |
| 5 | ผู้บรรยายเสนอให้ประมาณ p-value ของ Johansen จากระยะห่างระหว่าง statistic กับ critical value และเตือนเองว่าเป็น heuristic ใช้กรองคู่จำนวนมากหรือตัดสินใจแบบไม่เป็นทางการใน backtest | interpretation (ผู้เขียน) | p. 19 |
| 6 | half-life: fit Δε_t = α + βε_{t−1} + η_t แล้ว Half-Life ≈ ln(2) / (−ln(1 + β)) · half-life สั้น = กลับสู่ค่าเฉลี่ยเร็ว = รอบเทรดสั้น | fact | p. 21 |
| 7 | จำนวนครั้งที่ AR(1) (ค่าสัมบูรณ์ของ ϕ < 1) ตัดค่าเฉลี่ยต่อหน่วยเวลาประมาณ (1/π)·arccos(ϕ) · ϕ ใกล้ 0 ตัดบ่อย · ϕ ใกล้ 1 ตัดน้อย | fact | p. 20 |
| 8 | ตาราง 7 แบบของคู่ Y/X: Stock/Stock (pairs trading), Stock/Portfolio, Spot/Perpetual (funding rate arb), Spot/Future (cash-and-carry), Spot/CFD (swap arb), Spot/Option (volatility arb), Spot at t/Spot at t−1 (latency arb) พร้อม arbitrage driver แต่ละแบบ | fact | p. 22 |
| 9 | แบ่งประเภท StatArb 5 มิติ: product · frequency · จำนวนสินทรัพย์ · purpose (mean-reversion หรือ predictability) · dependency structure (linear, cointegration, nonlinear เช่น copula, regime-switching) | fact | p. 24–28 |
| 10 | ผู้บรรยายจัดอันดับตลาด: crypto ง่ายที่สุด (ค่าธรรมเนียมต่ำ เปิด 24/7 correlation และ cointegration สูง แต่ short ยาก มี counterparty risk) · US equity ง่าย (short ได้ คู่เยอะ แต่ค่าธรรมเนียมสูงกว่า) · forex ปานกลาง (คู่ที่สภาพคล่องดีมีน้อย) | interpretation (ผู้เขียน) | p. 31–33 |
| 11 | ผู้บรรยายแนะนำว่ารายย่อยไม่ควรทำ latency arbitrage เพราะสถาบันมีความเร็วและโครงสร้างพื้นฐานเหนือกว่า ควรศึกษา market microstructure แทน | interpretation (ผู้เขียน) | p. 51 |
| 12 | cash-and-carry: ภายใต้ F_t = S_t(1 + r)^{T−t} ถ้า F_t สูงกว่าให้ซื้อ spot ขาย futures ถือจนครบกำหนด กำไร = F_t − S_t(1 + r)^{T−t} · ถ้าต่ำกว่าให้ทำกลับด้าน (reverse cash-and-carry) | fact | p. 55, 57–58 |
| 13 | funding rate arbitrage: short perpetual + long spot เท่ากันเพื่อเป็น delta-neutral แล้วรับ funding เป็นงวด (ตัวอย่าง "ทุก 8 ชั่วโมง") เงื่อนไขคือ funding rate ต้องมากกว่าต้นทุนเงินทุนและค่าธรรมเนียม · ความเสี่ยงที่ระบุ: execution, volatility, funding rate ผันผวน, platform, borrowing cost | fact | p. 61, 63, 65 |
| 14 | ทิศทางของ crack spread ไม่สอดคล้องกันในสไลด์: p. 67 นิยาม Spread = 2·P_gasoline + 1·P_diesel − 3·P_crude แต่เขียนว่า "long spread" คือซื้อ crude ขาย product เมื่อคาดว่า spread กว้างขึ้น ซึ่งขาดทุนถ้า spread ตามสูตรนั้นกว้างขึ้น ขณะที่ p. 68 บอกให้ขาย crude ซื้อ product | interpretation (เรา) | p. 67–68 |
| 15 | p. 55 เขียนสูตรหลังแทนค่าเป็น S_t − S_t(1 + r)^{T−t} = ε_t ทั้งที่แทน F_t ลงใน Spread = F_t − S_t ควรได้ F_t − S_t(1 + r)^{T−t} (ตรงกับสูตรกำไรใน p. 57) น่าจะพิมพ์ผิด | interpretation (เรา) | p. 55, 57 |

## ขัดหรือเสริมกับเอกสารอื่น
- เอกสารแรกใน vault ยังไม่มีอะไรให้เทียบ · ใน `raw/pdf/` มีเอกสาร StatArb อีกสองชิ้น (`popquants_statistical_arbitrage.pdf`, `popquants_statistical_arbitrage_strategy3.pdf`) ที่ยังไม่ได้ ingest
- เพิ่ม 2026-12-02: ซอร์สโค้ดประกอบการสอน [[marupanthorn-statarb-notebook-2026]] สาธิตโค้ดจริงบนข้อมูล Refinitiv ปี 2018–2026 (`Gold/Silver/Platinum` และ `SET50` กับหุ้นไทย 5 ตัว) ขยายวิธีแยก `price beta` vs `return beta` (Cell 19–21) และเพิ่ม Kalman dynamic hedge (Cell 35–42) กับ VECM (Cell 49) ที่ไม่ได้ลงโค้ดละเอียดในสไลด์ แต่ยังไม่มีการคำนวณ P&L/backtest เช่นเดียวกับสไลด์ · ส่วน heuristic p-value ของ Johansen บน p. 19 ไม่ได้ถูกใช้ในโค้ด Cell 45 (เทียบ critical value 95% ตรงๆ แทน)

## Open questions
- สไลด์ไม่มีผล backtest ต้นทุน หรือช่วง in-sample/out-of-sample ในข้อความเลย กราฟกรณีศึกษา (p. 38–43, 56, 62, 69) ใช้ข้อมูลช่วงไหน ยังไม่ได้ตรวจจากภาพ
- p. 13 เขียน error แบบ mean-reverting เป็น ϵ_t = θ(µ − ϵ_{t−1}) + η_t ถ้าอ่านตามตัวอักษรจะเป็น AR(1) ที่สัมประสิทธิ์ติดลบ ต่างจากรูป Δϵ_t ใน p. 21 ผู้บรรยายตั้งใจหมายถึงรูปไหน (interpretation เรา) · ตอบแล้วจาก [[marupanthorn-statarb-notebook-2026]] Cell 25: โค้ดจริงใช้รูป `Δε_t = α + λ ε_{t−1} + η_t` สอดคล้องกับ p. 21
- p. 22 จัด latency arbitrage เป็นคู่ "spot at t vs spot at t−1" แต่ p. 46–47 อธิบายเป็นราคาหุ้นเดียวกันบนสองตลาด สองนิยามนี้ใช้กับข้อมูลต่างกัน
- p. 68 ระบุ dependency ของ crack spread ว่า "Congregation" น่าจะหมายถึง cointegration · p. 70–71 ซ้ำกับ p. 45–46 (หัวข้อ 5.5 ใช้ชื่อเดียวกับ 5.1)
- สูตร mean crossing (p. 20) ใช้ได้กับ ε ที่แจกแจงแบบใด สไลด์ไม่ได้ระบุเงื่อนไข และไม่ได้อ้างที่มา

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]]
- บทความ: [[marupanthorn-statistical-arbitrage-2025-explained]]
- โค้ดประกอบ: [[marupanthorn-statarb-notebook-2026]]
