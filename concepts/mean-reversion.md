---
type: concept
title: "Mean reversion (OU process, half-life)"
summary: "process ที่ดึงกลับสู่ค่าเฉลี่ย · รูป AR(1) / Ornstein–Uhlenbeck · วัดความเร็วด้วย half-life และจำนวนครั้งที่ตัดค่าเฉลี่ย"
aliases: ["mean-reverting process", "Ornstein-Uhlenbeck", "OU process", "half-life", "AR(1)"]
model: "claude-opus-5-5 · Gemini 4 Neon · Gemini 4 Carbon"
tags: [concept]
created: 2026-11-30
---

# Mean reversion (OU process, half-life)

## นิยาม
process ที่มีแนวโน้มกลับสู่ค่าเฉลี่ยระยะยาว แกว่งรอบค่าเฉลี่ยแทนที่จะลอยออกไปเรื่อยๆ ([[marupanthorn-statistical-arbitrage-2025]] p. 7)

## ทำไมสำคัญ
เป็นสมมติฐานที่ทำให้ spread ของ StatArb ทำเงินได้ ความเร็วในการกลับบอกว่าจะถือ position นานเท่าไร ([[marupanthorn-statistical-arbitrage-2025]] p. 21)

## สิ่งที่เรารู้ตอนนี้
- รูป discrete: x_{t+1} = α + βx_t + ε_t โดย 0 < β < 1 · OU process คือรูป continuous-time dε_t = θ(µ − ε_t)dt + σdW_t
  ([[marupanthorn-statistical-arbitrage-2025]] p. 8, 21)
- half-life ประมาณจาก regression Δε_t = α + βε_{t−1} + η_t แล้วใช้ ln(2) / (−ln(1 + β)) ([[marupanthorn-statistical-arbitrage-2025]] p. 21) · ในโค้ดจริงของชุดเดียวกันใช้รูปประมาณค่าต่อเนื่อง `half_life = −ln(2) / λ` จาก OLS ของ `Δε_t` บน `[1, ε_{t−1}]` และเตือนว่าเมื่อ ADF ไม่ผ่าน ไม่ควรตีความ half-life โดยลำพังว่าเป็นหลักฐาน mean reversion ([[marupanthorn-statarb-notebook-2026]] Cell 25)
- จำนวนครั้งที่ AR(1) ตัดค่าเฉลี่ยต่อหน่วยเวลาประมาณ (1/π)·arccos(ϕ): ϕ ใกล้ 0 ตัดบ่อย ϕ ใกล้ 1 ตัดน้อย ([[marupanthorn-statistical-arbitrage-2025]] p. 20)
- ผู้บรรยายจัด pairs trading เป็น "ขั้นแรก" ของ mean reversion process ([[marupanthorn-statistical-arbitrage-2025]] p. 7 interpretation ผู้เขียน)
- การกลับสู่ค่าเฉลี่ยขึ้นกับสาเหตุของความเบี่ยง: แรงขายชั่วคราว (ถูกถอนเงิน, rebalance) อาจกลับ แต่ถ้าพื้นฐานเปลี่ยน spread อาจไปอยู่ระดับใหม่ถาวร z-score สูงบอกแค่ว่าเบี่ยงมาก ไม่ได้บอกว่าจะกลับ
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 10–11, 23, 37 (OCR) interpretation ผู้เขียน)

- Avellaneda & Lee model residual เป็น OU บน window 60 วัน ใช้ τ = 1/κ เป็นเวลาลักษณะของการกลับ และเลือกเฉพาะหุ้นที่ κ > 8.4 · ปี 2007 τ มี median 7.5 วันทำการ ([[avellaneda-2010-statistical-arbitrage]] p. 16–19 Table 3)
  τ = 1/κ เป็นคนละนิยามกับ half-life ใน [[marupanthorn-statistical-arbitrage-2025]] p. 21 ต้องระวังเมื่อเทียบตัวเลข (interpretation เรา)
- s-score = (X − m)/σ_eq โดย σ_eq = σ/√(2κ) เป็นระยะจากค่าเฉลี่ยในหน่วย SD ที่สมดุล ใช้เปิด ±1.25 ปิด 0.75 / −0.50 ([[avellaneda-2010-statistical-arbitrage]] p. 19–20)
- อีกตัววัดความกลับสู่ค่าเฉลี่ยคือ **Hurst exponent (H)** (H < 0.5 = anti-persistent / กลับทิศ, H = 0.5 = Brownian motion, H > 0.5 = persistent) ประมาณด้วย Generalized Hurst Exponent (GHE) · [[ramos-requena-2020-pair-formation]] เสนอเลือก `b` ที่ทำให้ H(p_A − b p_B) ต่ำที่สุดโดยไม่ต้องบังคับว่า spread ต้อง stationary แท้ (p. 4–5)
- **สัดส่วนความแปรปรวนจาก mean reversion (`R^2_{MR}`):** ในโมเดล Partial Cointegration (`W_t = M_t + R_t`) วัดด้วย `R^2_{MR} = 2σ_M^2 / [2σ_M^2 + (1+ρ)σ_R^2]` · การจำลองพบว่าทั้ง CI และ PCI ไม่ทำกำไรเมื่อ `R^2_{MR} < 0.5` และ PCI ชนะ CI ชัดเมื่อ `R^2_{MR} > 0.5` และ `ρ < 0.9` ([[clegg-2018-partial-cointegration]] WP p. 5, 20)
- **การติดตาม mean reversion แบบออนไลน์ (Bayesian TVAR(1)):** [[triantafyllopoulos-2011-dynamic-spreads]] ให้ `y_t = A_t + B_t y_{t−1} + ε_t` ปรับตามเวลาด้วย component discount factors `(δ_1, δ_2)` ให้ posterior แบบ Student-t และพิสูจน์ว่า spread ยังกลับสู่ค่าเฉลี่ยเมื่อ `|B_t| < 1` (Theorem 1) จึงใช้เฝ้าจับการเปลี่ยนระบอบ/stop-loss แบบเรียลไทม์ได้ (WP p. 8–14, 19)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[marupanthorn-statistical-arbitrage-2025]] | เพิ่ม | สูตร AR(1)/OU, half-life และ mean crossing | p. 7–8, 20–21 |
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | mean reversion เป็นสมมติฐาน ไม่ใช่สิ่งแน่นอน: spread อาจไปสู่ equilibrium ใหม่เมื่อพื้นฐานเปลี่ยน | p. 10–11, 17, 37 (OCR) |
| [[avellaneda-2010-statistical-arbitrage]] | เพิ่ม | OU บน residual หลังหัก factor · τ = 1/κ · κ filter · s-score และกฎเทรด | p. 16–20 |
| [[ramos-requena-2020-pair-formation]] | เพิ่ม | ใช้ Hurst exponent (GHE) วัดความ anti-persistent และหา hedge ratio `b` ที่ทำให้ H ต่ำสุด | p. 4–5 |
| [[clegg-2018-partial-cointegration]] | เพิ่ม | แยก spread เป็น AR(1) M_t + random walk R_t · นิยาม R^2_MR · พบว่าต้องมี R^2_MR > 0.5 จึงเทรดทำกำไรได้ในจำลอง | WP p. 5, 18, 20 |
| [[triantafyllopoulos-2011-dynamic-spreads]] | เพิ่ม | Bayesian TVAR(1) ออนไลน์ด้วย discount factors · เงื่อนไข |B_t| < 1 พร้อม credible band สำหรับตรวจจับการสูญเสีย mean reversion | WP p. 8–16, 21–23 |
| [[marupanthorn-statarb-notebook-2026]] | ยืนยัน | โค้ดจริงใช้ OLS ของ Δε_t บน ε_{t−1} และ half_life = −ln(2)/λ (คลายปมสมการ p. 13 vs p. 21 ในสไลด์) พร้อมเตือนไม่ให้ดู half-life ลำพังเมื่อ ADF ไม่ผ่าน | Cell 25 |

## ข้อมูลที่ขัดกัน
- ภายในเอกสารเดียว: p. 13 เขียน error แบบ mean-reverting เป็น ϵ_t = θ(µ − ϵ_{t−1}) + η_t ไม่ใช่รูป Δϵ_t แบบ p. 21
  ([[marupanthorn-statistical-arbitrage-2025]] p. 13, 21 interpretation เรา) ยังไม่เลือกว่ารูปไหนคือความตั้งใจของผู้บรรยาย
  · อัปเดต 2026-12-02: โค้ดประกอบสไลด์ใน [[marupanthorn-statarb-notebook-2026]] (Cell 25) ถดถอย `Δε_t` บน `[1, ε_{t−1}]` แล้วคำนวณ `half_life = −ln(2)/λ` ยืนยันว่าผู้บรรยายตั้งใจใช้รูป `Δε_t` แบบ p. 21 และสมการบนสไลด์ p. 13 พิมพ์ตกพจน์ `ϵ_{t−1}` ฝั่งขวา (interpretation เรา)

## คำถามที่ยังเปิด
- สูตร mean crossing (p. 20) ต้องการเงื่อนไขการแจกแจงของ η หรือไม่ สไลด์ไม่ได้ระบุที่มา

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[cointegration]]
