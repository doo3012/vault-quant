---
type: concept
title: "Statistical Arbitrage (StatArb)"
summary: "StatArb คือการสร้างพอร์ตที่มูลค่าเป็น spread แบบ stationary แล้วเทรดเมื่อ spread เบี่ยงจากค่าเฉลี่ย · รวม pairs, triangulated votes, cash-and-carry, funding rate · สอง source ใช้วิธีสร้าง spread ต่างกัน"
aliases: ["StatArb", "stat arb", "pairs trading", "pair trading", "สถิติอาร์บิทราจ", "triangulated statistical arbitrage", "relative value"]
model: "claude-opus-5-5 · Gemini 4 Neon · Gemini 4 Carbon"
tags: [concept]
created: 2026-11-30
---

# Statistical Arbitrage (StatArb)

## นิยาม
กลยุทธ์ quant ที่ใช้วิธีสถิติหาความสัมพันธ์ระหว่างสินทรัพย์ แล้วหากำไรตอนที่ราคาเบี่ยงจาก equilibrium ทางสถิติชั่วคราว
([[marupanthorn-statistical-arbitrage-2025]] p. 10) · pairs trading คือกรณีที่มีสองสินทรัพย์

## ทำไมสำคัญ
เป็นตระกูลกลยุทธ์ที่ไม่พึ่งทิศทางตลาด (market-neutral) และเป็นหัวข้อของเอกสารหลายชิ้นใน `raw/pdf/` ที่รอ ingest

## สิ่งที่เรารู้ตอนนี้
- รูปทั่วไปคือหาน้ำหนัก F_i ที่ทำให้ ∑ F_i(X_i(t)) = ε_t เป็น stationary process กรณีสองสินทรัพย์คือ Y_t − βX_t = ε_t โดย β เป็น hedge ratio
  ([[marupanthorn-statistical-arbitrage-2025]] p. 11–12)
- ผู้บรรยายแยก "beginner" ที่ดูการบรรจบและแยกตัวของราคาสองตัว ออกจาก "senior" ที่สร้าง time series ใหม่ให้ stationary ก่อน เพื่อให้มี equilibrium จริง
  ([[marupanthorn-statistical-arbitrage-2025]] p. 34 interpretation ผู้เขียน)
- แบ่งประเภทได้ 5 มิติ: product · frequency (ms ถึงรายปี) · จำนวนสินทรัพย์ · purpose (mean-reversion หรือ predictability) · dependency structure
  ([[marupanthorn-statistical-arbitrage-2025]] p. 24–28)
- รูปแบบที่ใช้ spot เป็นขาหนึ่ง: funding rate arb (spot/perpetual) · cash-and-carry (spot/future) · swap arb (spot/CFD) · volatility arb (spot/option) · latency arb
  ([[marupanthorn-statistical-arbitrage-2025]] p. 22)
- cash-and-carry อาศัยการบรรจบของ futures กับ spot ตอนครบกำหนดภายใต้ cost-of-carry F_t = S_t(1 + r)^{T−t}
  ([[marupanthorn-statistical-arbitrage-2025]] p. 53, 55, 57–58)
- funding rate arb คือ short perpetual + long spot แบบ delta-neutral เพื่อรับ funding ใช้ได้เมื่อ funding สูงกว่าต้นทุนเงินทุนและค่าธรรมเนียม
  ([[marupanthorn-statistical-arbitrage-2025]] p. 61, 63)
- ผู้บรรยายมองว่า crypto เป็นตลาดที่เริ่มง่ายที่สุด และไม่แนะนำ latency arbitrage สำหรับรายย่อย
  ([[marupanthorn-statistical-arbitrage-2025]] p. 31, 51 interpretation ผู้เขียน)
- การสร้าง spread มีสองแนวใน vault: แบบมี hedge ratio β ที่ตรวจด้วยการทดสอบ cointegration ([[marupanthorn-statistical-arbitrage-2025]] p. 11, 16–18)
  กับแบบ log-price spread 1:1 และ rolling z-score ที่ไม่มีการทดสอบ cointegration แต่ให้มีเหตุผลทางเศรษฐกิจรองรับก่อน ([[popquants-statistical-arbitrage-workshop-2026]] p. 18, 50–51)
- triangulation: ใช้ทุกคู่เป็น "เสียง" ให้หุ้นรายตัว แล้วเทรดหุ้นที่ได้เสียงมากพอและไปทางเดียวกัน (Depth, Consistency) แทนการเทรดสองขาของทุกคู่
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 33–35, 58–60)
- ต้นทุนกิน Sharpe มาก: สไลด์ PopQuants รายงานตัวเลขจากบทความ Triangulated ที่ Sharpe ลดลงเมื่อสมมติต้นทุน 2 และ 5 bps
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 36, 39 ตัวเลขดู claim 6 ใน source note · เราอ้างผ่านสไลด์ ยังไม่ได้อ่านบทความ)
- เกณฑ์ Depth ของระบบ vote ต่างกันตามแหล่ง: บทความ Triangulated ≥ 4 ตามที่ workshop สรุป ([[popquants-statistical-arbitrage-workshop-2026]] p. 35) · ต้นแบบ Strategy 2 ≥ 2 ([[popquants-statistical-arbitrage-workshop-2026]] p. 60) · โค้ดสอน Strategy 3 ≥ 1 ([[popquants-13f-word2vec-strategy3-2026]] p. 4, 12)
  ทั้งสามใช้ Consistency > 0.5 เหมือนกัน · ทั้งสามเป็นระบบคนละตัว จึงยังไม่นับว่าขัดกัน
- โค้ดสอน Strategy 3 ถือหุ้นแค่ long 1 ตัว short 1 ตัว (±50%) และ flat ถ้าไม่ครบสองฝั่ง ไม่มีโหมดฝั่งเดียว ([[popquants-13f-word2vec-strategy3-2026]] p. 5, 13–14)
  ส่วนบทความ Triangulated ตามที่ workshop สรุปถือ 25 + 25 ตัว ([[popquants-statistical-arbitrage-workshop-2026]] p. 35)
- source แรกที่มีผล backtest คือ workshop ของ PopQuants แต่เป็นตัวเลขที่ผู้สอนรายงาน ช่วงเดียว ไม่มี out-of-sample จึงยังไม่ใช่หลักฐานว่ามี edge
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 53, 97 interpretation เรา)

- generalized pairs trading: จับหุ้นแต่ละตัวกับ sector ETF หรือ PCA factors แทนหุ้นคู่ แล้วเทรด residual · hedge ด้วย β จาก regression window 60 วัน ([[avellaneda-2010-statistical-arbitrage]] p. 2–3, 14, 20)
  หลังต้นทุน PCA Sharpe 1.44 ช่วง 1997–2007 แต่ 0.9 ช่วง 2003–2007 ([[avellaneda-2010-statistical-arbitrage]] p. 1 · WP 2008 ตัวเลขอาจต่างจากฉบับตีพิมพ์) · เป็น paper แรกใน vault ที่มีผล backtest ช่วงยาว
- พอร์ต pairs หลายคู่มีความเสี่ยงซ่อนจากหุ้นที่อยู่หลายคู่: สองคู่ที่ใช้หุ้นร่วมกันมี covariance เป็นบวก ([[qureshi-2024-graphical-matching]] p. 8)
  การเลือกคู่ด้วย maximum weight matching (หุ้นละหนึ่งคู่) บน S&P 500 ม.ค. 2017–พ.ค. 2023 ได้ net Sharpe 1.12 เทียบ −0.49 / −0.13 ของ top-250 p-value ([[qureshi-2024-graphical-matching]] p. 21 Table 3 · ช่วงเดียว ไม่มี out-of-sample ต้นทุน 1% ต่อปี) รายละเอียดใน [[pair-selection]]
- การรวมสัญญาณของหลายคู่เป็นคะแนนรายหุ้นมีอีกรูปแบบคือ potential method บน preference graph ซึ่งให้คะแนนรายหุ้นเท่ากับค่าเฉลี่ย z-score ของทุกคู่ ([[saric-2024-preference-graph]] WP p. 5) แนวเดียวกับ triangulation ข้างบน (interpretation เรา) · หลังต้นทุน 0.1% และเทรดที่ราคาเปิดวันถัดไป ได้ excess return 14.03% ต่อปีบน 553 หุ้น 1990–2019 ([[saric-2024-preference-graph]] WP p. 8, 10 · ไม่มี out-of-sample และไม่บอกแหล่งข้อมูล)
- ความถี่ intraday: ระบบของ Toshiba เปิดและปิดคู่ภายในวันจาก market graph ของหุ้น 15 ตัวใน TSE ด้วย latency 33 µs · simulation ส.ค. 2017–ส.ค. 2022 ได้ 7.5% ต่อปี Sharpe 0.79 หลังค่า spread และค่าคอมมิชชัน และการเทรดจริง 125 วันได้ราคาที่ตั้งใจ 93.4% ([[tatsumura-2023-market-graph]] WP p. 1, 6) · กำไรสะสมใน Figure 6 หยุดเพิ่มหลังต้นปี 2020 (อ่านจากภาพ interpretation เรา)
- graph ใช้ในขั้นสร้าง residual ได้ด้วย: GIDF ให้น้ำหนักต่อ factor ของหุ้นแต่ละตัวขึ้นกับ graph ความสัมพันธ์หลังตัด eigenmode หลัก แล้วเทรด residual ด้วยกฎ s-score ของ Avellaneda–Lee · S&P 500 point-in-time 2015–2024 gross Sharpe 1.781 เทียบ PCA 0.550 และ FF6 0.930 ([[zhu-2026-graph-factor-statarb]] WP p. 12 Table 2)
  · turnover รายวันราว 154% ทำให้ net Sharpe เป็น 0.900 ที่ 2 bps และ −0.426 ที่ 5 bps · ทุกวิธีในตารางติดลบที่ 5 bps ([[zhu-2026-graph-factor-statarb]] WP p. 19 Table 7) · เปิดสถานะที่ราคาปิดเดียวกับสัญญาณ (WP p. 12)
  · baseline PCA แบบ Avellaneda–Lee ในงานนี้ได้ gross Sharpe 0.550 ช่วง 2015–2024 ต่ำกว่าที่ [[avellaneda-2010-statistical-arbitrage]] รายงานหลังต้นทุนช่วง 1997–2007 (1.44 p. 1) · คนละช่วง คนละ universe และคนละรายละเอียด จึงยังไม่นับว่าขัดกัน แต่สอดคล้องกับที่ Avellaneda เองพบว่าผลลดลงหลัง 2002
- StatArb แบบกลุ่ม: แบ่งหุ้นด้วย clustering บน correlation ของ residual return แล้ว long ตัวที่แย่กว่าค่าเฉลี่ยกลุ่ม short ตัวที่ดีกว่า ถือ 3 วัน ได้ 10–12% ต่อปี Sharpe 0.85–1.11 ช่วง 2000–2022 ([[jin-2023-correlation-clustering]] WP p. 9, 13 · ไม่หักต้นทุน ไม่มี out-of-sample) · industry FF12 ได้ Sharpe 1.08 ใกล้กัน
  · เมื่อ replicate แล้วหักต้นทุน 0.05% ต่อครั้ง ผลตอบแทนต่อปีเหลือ 2.44% Sharpe 0.28 ต่ำกว่า SPY และต้นทุนสะสมสูงกว่ากำไรสุทธิราวสี่เท่า ([[korniejczuk-2024-graph-clustering]] p. 7–8 Table 1) · ดูข้อมูลที่ขัดกัน
- การเทียบระยะยาว 52 ปีระหว่าง spread 1:1 (Distance) กับ OLS hedge ratio β (Cointegration) และ Copula บนหุ้นสหรัฐ CRSP 1962–2014 พร้อมต้นทุนแปรตามเวลา: หลังต้นทุน Distance ได้ 38 bps/เดือน (monthly Sharpe 0.3498) สูสีมากกับ Cointegration 33 bps/เดือน (0.3497) ขณะที่ Copula เหลือ 5 bps (ไม่ significant) · ช่วงวิกฤต 11 ปีที่ S&P 500 แย่สุด Cointegration ทำ Sortino ดีกว่า (0.84 เทียบ 0.64) · แต่ทุกวิธีมี Sharpe ลดลงตั้งแต่หลัง 1985 และสองวิธีเทรดคนละชุดคู่ ([[rad-2016-pairs-trading]] WP p. 1, 17–21, 27)
- การเทียบ 6 วิธีคำนวณ hedge ratio `b` บนชุดคู่เดียวกันด้วยน้ำหนักคง gross exposure `1/(b+1)` และ `b/(b+1)` (EW 1:1, volatility, L1 distance, return OLS, log-price OLS, min Hurst): ช่วง 1999–2003 วิธีประมาณ `b` ชนะ EW 75–83% แต่ช่วง 2007–2012 EW กลับมาสูสีหรือชนะ · อย่างไรก็ตาม paper มี survivorship bias ชัด (universe ปัจจุบันย้อนหลัง) เลือกเฉพาะช่วงวิกฤต และไม่ระบุอัตราต้นทุน ([[ramos-requena-2020-pair-formation]] p. 5, 8–10, 14)
- **กับดักบัญชี P&L ของ dynamic hedge ratio (phantom mean reversion):** เมื่อประมาณ `(α_t, β_t)` ซ้ำด้วย rolling OLS, EWMA หรือ Kalman filter แล้วคิด P&L จาก `q_{t−1}(s_t − s_{t−1})` จะมีพจน์หลอก `−q_{t−1}(Δβ_t x_t + Δα_t)` ที่ไม่มีใครเทรดได้จริง สร้าง median Sharpe +4.4 ถึง +14.8 บนคู่ random walk อิสระ 400 คู่ทั้งที่ไม่มี look-ahead · ต้องคิด P&L จากขาหุ้นจริงและรัน random-walk null test เสมอ ([[shcherbyna-2026-phantom-mean-reversion]] WP p. 1–3, 5–6)
- **Partial Cointegration (PCI):** แยก spread `X_2 − βX_1` เป็นส่วนกลับสู่ค่าเฉลี่ย `M_t` + random walk `R_t` ด้วย Kalman filter (คง `β` ตลอดงวด) บน S&P 500 point-in-time 1990–2015 หลังต้นทุน 5 bps ได้ 12.34%/ปี (Sharpe 1.11) ขณะที่ GGR 1:1 (−0.55) และ OLS CI (−0.24/−0.37) ติดลบทั้งคู่ · แต่กำไรกระจุกช่วง 1990–2001 (+22.3%/ปี) และ GFC 2008–2009 (+48.9%/ปี) ส่วนปี 2010–2015 ทุกวิธีรวม PCI ติดลบ (−2.76%/ปี, Sharpe −0.57) ([[clegg-2018-partial-cointegration]] WP p. 5, 18, 26–29)
- **ความหมายทางมิติของ hedge ratio (`price beta` vs `return beta`) และกับดักแปลงหน่วยซ้ำ:** โค้ดประกอบสไลด์ Marupanthorn แยก `price beta` (อัตราส่วนจำนวนหน่วยจากระดับราคา สำหรับทดสอบ cointegration เช่น `Gold–Silver` ได้ `54.0734`) ออกจาก `return beta` (สัดส่วนเงินลงทุนไร้หน่วยจาก log return ได้ `0.3833` ต้องคูณอัตราส่วนราคา `2,062.7950 / 23.7800` จึงเป็น `33.2498` หน่วย) พร้อมโค้ด Kalman dynamic hedge บนราคาปรับฐานวันแรก (`y/y_0, x/x_0`, `q_beta = 10^−4.6`, `r = 10^−3.1`) · และพบตัวอย่างข้อผิดพลาดจริงใน Cell 51 ที่นำ eigenvector ของระดับราคาดิบ (`[1, −109.16, 2.47]` ซึ่งเป็นจำนวนหน่วยอยู่แล้ว) ไปคิดเป็นมูลค่าดอลลาร์แล้วหารราคาซ้ำอีกชั้น จนสัดส่วนหน่วยเพี้ยนเป็น `1 : −9,019` ([[marupanthorn-statarb-notebook-2026]] Cell 16, 19–21, 36, 47, 51)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[marupanthorn-statistical-arbitrage-2025]] | เพิ่ม | นิยาม สูตรทั่วไป taxonomy 5 มิติ และกรณีศึกษา 4 แบบ (ไม่มีผล backtest) | p. 10–12, 22–28, 44–71 |
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | pairs → triangulated votes → เลือกคู่ด้วย 13F embeddings พร้อมผล backtest ที่ผู้สอนรายงาน | p. 47–98 |
| [[popquants-13f-word2vec-strategy3-2026]] | เพิ่ม | กฎของโค้ดสอน Strategy 3: เฉลี่ย vote ไม่ถ่วงน้ำหนัก · Depth ≥ 1 · Consistency > 0.5 · long 1 short 1 หรือ flat · universe 4 หุ้น | p. 3–5, 12–14, 18 |
| [[popquants-statistical-arbitrage-workshop-2026]] | แย้ง (บางส่วน) | ใช้ spread 1:1 ไม่มี hedge ratio และไม่ทดสอบ cointegration ต่างจากแนวของ Marupanthorn | p. 50 |
| [[avellaneda-2010-statistical-arbitrage]] | เพิ่ม | generalized pairs trading ด้วย β บน ETF / PCA factors + OU s-score · ผลอ่อนลงหลัง 2002 · ไม่ได้เทียบกับ spread 1:1 | p. 1–43 |
| [[jin-2023-correlation-clustering]] | เพิ่ม | StatArb แบบกลุ่มจาก signed clustering · market neutral (correlation กับ SPY ราว 0) · ผลใกล้กับกลุ่ม industry · ไม่หักต้นทุน | WP p. 9–17 |
| [[zhu-2026-graph-factor-statarb]] | เพิ่ม | graph ความสัมพันธ์หลังตัด factor ช่วยสร้าง residual ที่เทรดได้ดีขึ้น (Sharpe +0.19 จากแบบไม่มี graph) · ผลหายที่ต้นทุน 5 bps · เทรดราคาปิดเดียวกับสัญญาณ | WP p. 5–19 |
| [[tatsumura-2023-market-graph]] | เพิ่ม | pairs trading intraday ระดับ µs บน TSE ด้วย market graph และ Ising machine · simulation 7.5% ต่อปี Sharpe 0.79 แต่กำไรเกือบทั้งหมดก่อนปี 2020 · เทรดจริงเทียบเฉพาะยอดซื้อขาย | WP p. 2–8 |
| [[saric-2024-preference-graph]] | เพิ่ม | รวมสัญญาณขัดกันของทุกคู่เป็นคะแนนรายหุ้นด้วย potential method · spread 1:1 สถิติถึง t−1 · ต้นทุน 0.1% ราคาเปิดวันถัดไป | WP p. 4–14 |
| [[korniejczuk-2024-graph-clustering]] | แย้ง (บางส่วน) | replicate กลยุทธ์ของ Jin et al. แล้วผลหายเมื่อหักต้นทุน 0.05% · กลยุทธ์ใหม่ที่กรองด้วย ML ได้กำไรส่วนใหญ่จากหุ้นสองตัว และใช้ out-of-sample ซ้ำ | p. 7–8, 19–29 |
| [[qureshi-2024-graphical-matching]] | เพิ่ม | ความเสี่ยงจากหุ้นซ้ำหลายคู่ในพอร์ต pairs · maximum weight matching ลด covariance และ turnover · ใช้ β hedge จาก regression ทุกกรณี | p. 8, 16, 19–24 |
| [[rad-2016-pairs-trading]] | เพิ่ม | เทียบ Distance (1:1) vs Cointegration (OLS β) vs Copula 1962–2014 · หลังต้นทุน 1:1 กับ β สูสีมาก (38 vs 33 bps/ด., monthly Sharpe 0.35 เท่ากัน) · ช่วงวิกฤต β ดีกว่า · แต่เทรดคนละชุดคู่ | WP p. 1, 17–21, 27 |
| [[ramos-requena-2020-pair-formation]] | เพิ่ม | สูตรน้ำหนัก 1/(b+1) และ b/(b+1) เทียบ 6 วิธีหา b บนชุดคู่เดียวกัน · 1999–2003 ชนะ EW แต่ 2007–2012 EW สูสี/ชนะ · มี survivorship bias และไม่บอกต้นทุน | p. 5, 8–10, 14 |
| [[shcherbyna-2026-phantom-mean-reversion]] | เพิ่ม | พิสูจน์ phantom P&L = −q(Δβx + Δα) เมื่อคิดกำไร rolling/Kalman β จาก Δspread · เสก Sharpe +4.4..+14.8 บน random walk · เสนอ leg accounting + null test | WP p. 1–6 |
| [[clegg-2018-partial-cointegration]] | เพิ่ม | PCI แยก spread เป็น AR(1) M_t + random walk R_t (β คงที่) · S&P 500 1990–2015 ได้ Sharpe 1.11 ชนะ GGR/CI ที่ติดลบ แต่ปี 2010–2015 ติดลบหมด (−2.76%/ปี) | WP p. 5, 18, 25–29 |
| [[triantafyllopoulos-2011-dynamic-spreads]] | เพิ่ม | Bayesian TVAR(1) ออนไลน์ติดตาม |B_t| < 1 พร้อม FLS สำหรับปรับ β_t แบบ recursive · ไม่มี backtest | WP p. 4, 9, 13, 19–20 |
| [[marupanthorn-statarb-notebook-2026]] | เพิ่ม | โค้ดจริงแยก price beta (หน่วย) vs return beta (สัดส่วนเงิน) · Kalman บนราคาปรับฐาน · Johansen/VECM (ไม่มี P&L · มี bug หารราคาซ้ำใน Cell 51) | Cell 16, 19–21, 36, 41, 47–51 |

## ข้อมูลที่ขัดกัน
| เรื่อง | ฝั่งที่ 1 | ฝั่งที่ 2 |
|---|---|---|
| วิธีสร้างและตรวจ spread | Y − βX โดย β เป็น hedge ratio และตรวจ stationarity ด้วย ADF / Johansen ([[marupanthorn-statistical-arbitrage-2025]] p. 11, 16–18 ลงวันที่ 2025-10-04) | ln P_A − ln P_B แบบ 1:1 ไม่มี hedge ratio จาก regression ใช้ rolling z-score และเหตุผลทางเศรษฐกิจแทนการทดสอบ ([[popquants-statistical-arbitrage-workshop-2026]] p. 50–51 ไม่ระบุวันที่ ใช้ข้อมูลถึง 2026-11-19) |

ยังไม่เลือกฝั่ง: ทั้งสองไม่ได้แสดงผลเทียบกันว่าวิธีไหนให้ spread ที่กลับสู่ค่าเฉลี่ยได้ดีกว่า และ PopQuants ระบุเองว่า 1:1 อาจ neutralize ความเสี่ยงได้ไม่ครบ

เพิ่ม 2026-12-01: [[saric-2024-preference-graph]] อยู่ข้าง spread 1:1 (z-score ของ log price ratio p. 9) แต่ไม่ได้เทียบกับ β hedge เช่นกัน

เพิ่ม 2026-12-01: [[qureshi-2024-graphical-matching]] ก็ใช้ β จาก regression และ ADF (p. 13, 16) แต่ไม่ได้เทียบกับ 1:1 เช่นกัน

เพิ่ม 2026-12-01: [[avellaneda-2010-statistical-arbitrage]] อยู่ข้าง β hedge (ใช้ regression ทุก strategy p. 14, 20) แต่ไม่ใช้ ADF / Johansen ตรวจด้วยความเร็ว κ ของ OU แทน (p. 16, 19) และไม่มีการเทียบกับ 1:1 จึงยังไม่ตัดสินข้อขัดแย้งนี้ ดู [[H-001]]

เพิ่ม 2026-12-02: [[rad-2016-pairs-trading]] (WP 2016-02-15) เทียบ Distance (1:1) กับ Cointegration (Engle–Granger OLS β คงที่ 6 เดือน) บน CRSP 1962–2014 หลังต้นทุนได้ผลแทบเท่ากัน (38 เทียบ 33 bps/เดือน, monthly Sharpe 0.3498 เทียบ 0.3497, WP p. 17 Table 3) แต่ Cointegration ดีกว่าช่วงตลาดวิกฤต (Sortino 0.84 เทียบ 0.64, p. 27) · ยังตัดสิน [[H-001]] ไม่ขาดเพราะสองวิธีคัดชุดคู่ต่างกัน ไม่ได้ทดสอบนัยสำคัญของส่วนต่าง และใช้ฐานเงินทุน $1 เหมือนกันแม้ขาไม่เท่ากัน (WP p. 11, 16, 21)
- StatArb แบบกลุ่มจาก clustering มีกำไรทางเศรษฐกิจหรือไม่: [[jin-2023-correlation-clustering]] (WP 2023-09-04) สรุปว่ามี จากผลตอบแทน 10–12% ต่อปีที่ไม่หักต้นทุน (WP p. 13, 18) · [[korniejczuk-2024-graph-clustering]] (arXiv 2024-06-15) replicate แล้วได้ 10.24% เมื่อไม่หักต้นทุน แต่ 2.44% Sharpe 0.28 เมื่อหัก 0.05% ต่อครั้ง (p. 7 Table 1) · ทั้งสองไม่ได้ขัดกันเรื่องตัวเลขก่อนต้นทุน แต่ขัดกันที่ข้อสรุป · เราให้น้ำหนักกับผลหลังต้นทุนเพราะโปรโตคอล v1 วัดผลสุทธิ แต่ replication ใช้ข้อมูล Yahoo คนละแหล่งกับ CRSP ของต้นฉบับ
- ภายในเอกสารเดียว: ทิศทางของ crack spread trade ใน p. 67 ขัดกับสูตรในหน้าเดียวกันและกับ p. 68 ([[marupanthorn-statistical-arbitrage-2025]] p. 67–68 interpretation เรา)

## คำถามที่ยังเปิด
- ต้นทุนการเทรดและ slippage กินกำไรแต่ละรูปแบบเท่าไร ต้อง ingest เอกสารที่มีผลทดสอบจริง ([[jin-2023-correlation-clustering]] ไม่หักต้นทุนเลยแม้เทรดทุก 3 วัน)
- latency arbitrage นิยามเป็นราคาเดียวกันต่างเวลา (p. 22) หรือหุ้นเดียวกันต่างตลาด (p. 46–47)

## เกี่ยวข้องกับ
- [[cointegration]] · [[mean-reversion]] · [[asset-embeddings]] · [[look-ahead-bias]] · [[pair-selection]]
- [[popquants-statistical-arbitrage-workshop-2026-explained]] · [[avellaneda-2010-statistical-arbitrage-explained]]
- [[marupanthorn-statistical-arbitrage-2025-explained]]
