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
> · เพิ่ม 2026-12-02: เรนเดอร์หน้ากราฟทั้ง 11 หน้าเป็นภาพด้วย PyMuPDF (200 dpi) เก็บใน `assets/marupanthorn-statistical-arbitrage-2025/` (gitignored)
>   แล้วโมเดลอ่านจากภาพ รายละเอียดอยู่ใน `## ภาพในสไลด์ (อ่านจากภาพ)` · ข้อความและตัวเลขในหัวข้อนั้นมาจากการอ่านภาพ ไม่มีชั้นข้อความให้เทียบ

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

## ภาพในสไลด์ (อ่านจากภาพ)
อ่านโดย claude-opus-5-5 วันที่ 2026-12-02 จากภาพที่เรนเดอร์จากต้นฉบับ (sha256 ตรงกับ frontmatter) · ทุกข้อในหัวข้อนี้เป็นสิ่งที่เห็นในภาพ
ตัวเลขที่คัดมาเป็นป้ายที่พิมพ์ในภาพ ไม่ได้คำนวณใหม่ · สไลด์ไม่บอกแหล่งข้อมูลหรือวิธีสร้างกราฟ ยกเว้นที่เขียนไว้ในชื่อกราฟ

![[assets/marupanthorn-statistical-arbitrage-2025/p05-figure.png]]
*p. 5 · "Stationary Process Vs. Non-Stationary Process": series ยาว 200 จุดสองชุด พร้อม histogram ชุด non-stationary เดินออกจากศูนย์ลงไปราว −12 แล้วค่อยขึ้น histogram เบ้ ส่วนชุด stationary แกว่งรอบศูนย์ในช่วงประมาณ −3 ถึง 4 histogram เป็นรูประฆัง แกนเวลาเป็นเลขลำดับ ไม่ใช่วันที่ จึงน่าจะเป็นข้อมูลจำลอง (interpretation เรา)*

![[assets/marupanthorn-statistical-arbitrage-2025/p14-error-series.png]]
*p. 14 · ไม่มีชื่อกราฟในหน้า: error series รายวันตั้งแต่ 2023-01 ถึงราว 2025-05 แกว่งในช่วงประมาณ −1.5 ถึง 1.7 มีเส้น VaR ตั้งแต่ 1% ถึง 99% (ป้าย VaR 1% ≈ −1.46, VaR 99% = 1.5224) และ histogram + เส้น density ทางซ้าย series ข้ามระดับ VaR 50% (−0.0217) ไปมาหลายรอบ ไม่บอกว่าเป็น spread ของคู่ใด*

![[assets/marupanthorn-statistical-arbitrage-2025/p15-error-series.png]]
*p. 15 · "Error Time Series with VaR Zones": รูปแบบเดียวกับ p. 14 ช่วง 2023-01 ถึงราว 2025-07 แต่ series เคลื่อนจากราว −50 ขึ้นไปเกิน 100 ตอนท้าย ช่วง VaR 1%–99% กว้างจาก −48.1038 ถึง 93.5989 และ histogram เบ้ ใช้เป็นตัวอย่างฝั่งตรงข้ามของ p. 14 (interpretation เรา: สไลด์ไม่มีข้อความอธิบาย)*

![[assets/marupanthorn-statistical-arbitrage-2025/p38-figure.png]]
*p. 38 · "BTC VS BTC + ETH in Hour Time Frame": บนเป็นราคาปิด BTC/USDT ราว 40,000–73,000 ช่วง 2024-01-01 ถึงปลาย 2024-03 ล่างเป็น residual "BTC − beta*ETH" จาก regression ที่ไม่มีค่าคงที่ แกว่งระหว่างราว −5,000 ถึง 5,600 และจบที่จุดสูง ไม่บอกค่า β หรือผลทดสอบ*

![[assets/marupanthorn-statistical-arbitrage-2025/p39-figure.png]]
*p. 39 · "BTC VS BTC + ETH in Daily Time Frame": คู่เดียวกันแบบรายวัน ช่วง 2020-01 ถึงราว 2024-03 residual อยู่ใกล้ 5,000 ช่วงปี 2020 พุ่งขึ้นราว 30,000 ต้นปี 2021 ร่วงลงราว −20,000 ปลาย 2021 แล้วขึ้นอีกช่วงท้าย เมื่อเทียบกับ p. 38 ช่วงยาวกว่าแสดง residual ที่เปลี่ยนระดับเป็นช่วงๆ (interpretation เรา)*

![[assets/marupanthorn-statistical-arbitrage-2025/p41-figure.png]]
*p. 41 · caption ของสไลด์ "GBP VS GBP + EUR in 10M Time Frame" แต่ชื่อกราฟในภาพคือ "EUR/USD Close Price" และ residual "EURUSD − beta × GBPUSD" (no intercept) ช่วง 03-25 18:00 ถึง 03-27 ราว 17:00 ไม่ระบุปี ราคาอยู่ในช่วงประมาณ 1.261–1.266 residual อยู่ในช่วงราว ±0.0015*

![[assets/marupanthorn-statistical-arbitrage-2025/p43-figure.png]]
*p. 43 · "TSLA VS TSLL in 1M Time Frame": บนเป็น "Portfolio Value for 2025-03-12 (Regression Betas)" ป้ายในภาพ Betas: {'TSLL': 14.4876} และ intercept = 115.75 มูลค่าพอร์ตแกว่งระหว่างราว 115.55–116.0 ล่างเป็น TSLA กับ TSLL ที่ scale เป็น 0–1 ซึ่งทับกันเกือบสนิทตลอดวัน (ราว 09:30–16:00)*

![[assets/marupanthorn-statistical-arbitrage-2025/p48-figure.png]]
*p. 48 · "Latency Arbitrage on US Stocks": ราคาปิด TSLA_NASDAQ กับ TSLA_NYSE "First Day Only" วันที่ 03-14 (ไม่ระบุปี) ราว 241–251 ซึ่งทับกัน spread (NASDAQ − NYSE) แกว่งรอบศูนย์ในช่วงราว −0.36 ถึง 0.42 ตรงกับคำอธิบาย Panel 1–2 ใน p. 49*

![[assets/marupanthorn-statistical-arbitrage-2025/p56-figure.png]]
*p. 56 · caption "BTC VS BTC + Future in Hour Time Frame" แต่ legend ของ residual ในภาพคือ "BTC − beta*ETH" ราคาบนเป็น BTC/USDT ช่วง 2024-01-01 ถึง 2024-01-22 residual เคลื่อนจากราว −1,250 ขึ้นไปราว 400 แล้วทรงตัว*

![[assets/marupanthorn-statistical-arbitrage-2025/p62-figure.png]]
*p. 62 · caption "BTC VS BTC + Perpetual Future in Hour Time Frame" กราฟราคาบนดูเหมือนกับ p. 56 ทุกจุด ช่วงวันเดียวกัน legend ของ residual ก็เป็น "BTC − beta*ETH" แต่ residual แคบกว่ามาก (ราว −117 ถึง 25) และหลังวันที่ 5 แกว่งรอบศูนย์*

![[assets/marupanthorn-statistical-arbitrage-2025/p69-figure.png]]
*p. 69 · "Mean-Reverting Statistical Arbitrage Strategies in Crude Oil Markets": กราฟ "Crack Spread" (ดูเหมือนสร้างใน Excel) ช่วง 18/02/2014 ถึงราวปลาย 2017 ค่าอยู่ในช่วงประมาณ 8–33 ไม่ระบุหน่วยหรือสัดส่วน 3:2:1 ตาม p. 67 สูงสุดราวกลางปี 2015 และต่ำสุดราวปลาย 2014 กับ 10/2015*

ข้อสังเกตจากภาพ (interpretation เรา)
- ป้ายในภาพกับ caption ของสไลด์ไม่ตรงกันสามหน้า: p. 41 (caption GBP, ภาพ EURUSD − β×GBPUSD) · p. 56 และ p. 62 (caption พูดถึง future/perpetual แต่ legend เป็น BTC − β·ETH และราคาบนเป็น BTC/USDT เหมือนกันทั้งสองหน้า)
  จากภาพอย่างเดียวบอกไม่ได้ว่าเป็นการใช้ข้อมูลผิดชุดหรือแค่ลืมแก้ป้าย
- ไม่มีกราฟใดแสดง P&L ต้นทุน หรือการแบ่ง in-sample/out-of-sample ภาพทั้งหมดเป็น residual หรือ spread ช่วงเดียวที่ fit และดูในช่วงเดียวกัน
- p. 38 กับ p. 39 คือคู่เดียวกันต่าง timeframe ใช้ดูได้ว่า residual ที่ดูนิ่งในช่วงสั้นอาจเปลี่ยนระดับเมื่อดูช่วงยาว

## ขัดหรือเสริมกับเอกสารอื่น
- เอกสารแรกใน vault ยังไม่มีอะไรให้เทียบ · ใน `raw/pdf/` มีเอกสาร StatArb อีกสองชิ้น (`popquants_statistical_arbitrage.pdf`, `popquants_statistical_arbitrage_strategy3.pdf`) ที่ยังไม่ได้ ingest
- เพิ่ม 2026-12-02: ซอร์สโค้ดประกอบการสอน [[marupanthorn-statarb-notebook-2026]] สาธิตโค้ดจริงบนข้อมูล Refinitiv ปี 2018–2026 (`Gold/Silver/Platinum` และ `SET50` กับหุ้นไทย 5 ตัว) ขยายวิธีแยก `price beta` vs `return beta` (Cell 19–21) และเพิ่ม Kalman dynamic hedge (Cell 35–42) กับ VECM (Cell 49) ที่ไม่ได้ลงโค้ดละเอียดในสไลด์ แต่ยังไม่มีการคำนวณ P&L/backtest เช่นเดียวกับสไลด์ · ส่วน heuristic p-value ของ Johansen บน p. 19 ไม่ได้ถูกใช้ในโค้ด Cell 45 (เทียบ critical value 95% ตรงๆ แทน)

## Open questions
- สไลด์ไม่มีผล backtest ต้นทุน หรือช่วง in-sample/out-of-sample ในข้อความเลย กราฟกรณีศึกษา (p. 38–43, 56, 62, 69) ใช้ข้อมูลช่วงไหน ยังไม่ได้ตรวจจากภาพ
  · ตอบบางส่วนแล้ว 2026-12-02: อ่านช่วงวันที่จากแกนของภาพได้ (ดู `## ภาพในสไลด์ (อ่านจากภาพ)`) แต่ยังไม่รู้แหล่งข้อมูล ค่า β และปีของ p. 41, 48
- p. 56 และ p. 62 ใช้ข้อมูล futures/perpetual จริงหรือเป็นกราฟ BTC − β·ETH ที่ติด caption ผิด ต้องถามผู้บรรยายหรือหาโค้ดที่สร้างกราฟ ([[marupanthorn-statarb-notebook-2026]] ใช้ข้อมูลคนละชุด)
- p. 13 เขียน error แบบ mean-reverting เป็น ϵ_t = θ(µ − ϵ_{t−1}) + η_t ถ้าอ่านตามตัวอักษรจะเป็น AR(1) ที่สัมประสิทธิ์ติดลบ ต่างจากรูป Δϵ_t ใน p. 21 ผู้บรรยายตั้งใจหมายถึงรูปไหน (interpretation เรา) · ตอบแล้วจาก [[marupanthorn-statarb-notebook-2026]] Cell 25: โค้ดจริงใช้รูป `Δε_t = α + λ ε_{t−1} + η_t` สอดคล้องกับ p. 21
- p. 22 จัด latency arbitrage เป็นคู่ "spot at t vs spot at t−1" แต่ p. 46–47 อธิบายเป็นราคาหุ้นเดียวกันบนสองตลาด สองนิยามนี้ใช้กับข้อมูลต่างกัน
- p. 68 ระบุ dependency ของ crack spread ว่า "Congregation" น่าจะหมายถึง cointegration · p. 70–71 ซ้ำกับ p. 45–46 (หัวข้อ 5.5 ใช้ชื่อเดียวกับ 5.1)
- สูตร mean crossing (p. 20) ใช้ได้กับ ε ที่แจกแจงแบบใด สไลด์ไม่ได้ระบุเงื่อนไข และไม่ได้อ้างที่มา

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]]
- บทความ: [[marupanthorn-statistical-arbitrage-2025-explained]]
- โค้ดประกอบ: [[marupanthorn-statarb-notebook-2026]]
