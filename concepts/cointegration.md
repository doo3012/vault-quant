---
type: concept
title: "Cointegration และการทดสอบ stationarity ของ spread"
summary: "cointegration คือ linear combination ของ series ที่ non-stationary ที่ได้ผลเป็น stationary · ทดสอบด้วย ADF (spread เดียว) หรือ Johansen (หลาย series) ก่อนใช้ spread เทรด"
aliases: ["co-integration", "ADF test", "Augmented Dickey-Fuller", "Johansen test", "stationarity", "stationary process"]
model: "claude-opus-5-5 · Gemini 4 Neon · Gemini 4 Carbon"
tags: [concept]
created: 2026-11-30
---

# Cointegration และการทดสอบ stationarity ของ spread

## นิยาม
series ที่ไม่ stationary หลายตัวมี cointegration เมื่อมี linear combination ที่ stationary (ค่าเฉลี่ย ความแปรปรวน autocorrelation คงที่ตามเวลา)
([[marupanthorn-statistical-arbitrage-2025]] p. 6, 18)

## ทำไมสำคัญ
spread ที่ใช้เทรด StatArb ต้อง stationary จึงจะมีค่าเฉลี่ยให้กลับไปหา ถ้าไม่ผ่านการทดสอบ สัญญาณเข้าออกตามค่าเฉลี่ยก็ไม่มีฐาน ([[marupanthorn-statistical-arbitrage-2025]] p. 12, 16)

## สิ่งที่เรารู้ตอนนี้
- stationarity มีสองระดับ: strict (การแจกแจงร่วมไม่เปลี่ยน) และ weak (ค่าเฉลี่ยและความแปรปรวนคงที่ covariance ขึ้นกับ lag เท่านั้น)
  ([[marupanthorn-statistical-arbitrage-2025]] p. 6)
- ADF ทดสอบ spread หนึ่งเส้น: H0 มี unit root · ถ้า statistic ต่ำกว่า critical value ให้ปฏิเสธ H0 ว่า stationary
  ([[marupanthorn-statistical-arbitrage-2025]] p. 16)
- Johansen trace test ทดสอบหลาย series พร้อมกัน: H0 มี cointegration ไม่เกิน r ความสัมพันธ์ ([[marupanthorn-statistical-arbitrage-2025]] p. 18)
- Johansen ไม่ให้ p-value โดยตรง ผู้บรรยายเสนอประมาณจากระยะห่าง statistic กับ critical value และยอมรับว่าเป็น heuristic สำหรับกรองคู่จำนวนมาก
  ([[marupanthorn-statistical-arbitrage-2025]] p. 19 interpretation ผู้เขียน) · แต่ในโค้ด notebook ประกอบสไลด์ชุดเดียวกันไม่ได้ใช้ heuristic นี้ โดยเทียบ trace statistic กับ critical value 95% ตรงๆ แทน ([[marupanthorn-statarb-notebook-2026]] Cell 45)
- Shapiro–Wilk ใช้ตรวจว่า spread แจกแจงปกติหรือไม่ เพื่อรองรับการตั้ง threshold เป็นจำนวน standard deviation
  ([[marupanthorn-statistical-arbitrage-2025]] p. 17)
- ADF t-statistic ใช้เป็นคะแนนคู่ได้โดยตรง: [[qureshi-2024-graphical-matching]] regress log ราคาคู่ ทดสอบ ADF แบบ lag เดียวบน residual แล้วใช้ค่าลบของ t เป็นน้ำหนักเส้นใน graph สำหรับเลือกคู่ (p. 13) ดู [[pair-selection]]
- การกรองคู่จำนวนมากด้วย p-value สร้าง false positive จำนวนมาก: S&P 500 มีราว 125,000 คู่ ถ้าไม่มีคู่ใด cointegrated เลย เกณฑ์ p < 0.01 ที่ไม่แก้ multiple testing ยังให้คู่ผ่านราว 1,250 คู่ ([[qureshi-2024-graphical-matching]] p. 10)
- การทดสอบ cointegration แบบ Engle–Granger สองขั้น (เรียง SSD ก่อนแล้วคัดจนได้ 20 คู่ที่ cointegrated) บนหุ้นสหรัฐ 1962–2014 ได้ผลตอบแทนหลังต้นทุนสูสีกับ Distance 1:1 ที่ไม่ทดสอบ cointegration (33 เทียบ 38 bps/เดือน, monthly Sharpe 0.3497 เทียบ 0.3498) แต่ทำ Sortino ดีกว่าในช่วงตลาดวิกฤต (0.84 เทียบ 0.64) ([[rad-2016-pairs-trading]] WP p. 11, 17, 27)
- **Partial Cointegration (PCI):** ผ่อนคลายสมมติฐาน cointegration ให้ residual `W_t = M_t + R_t` มีทั้งส่วน AR(1) และ random walk แทนที่จะบังคับว่าทุก shock ต้องชั่วคราว · ทดสอบด้วย Likelihood Ratio Test (LRT) แทน ADF/Johansen แต่ต้องใช้ข้อมูลยาว ~1,000 วัน (48 เดือน) จึงมี power 50–87% ([[clegg-2018-partial-cointegration]] WP p. 3, 5, 10–11, 13)
- ตัวอย่างเชิงประจักษ์ว่า return correlation สูงไม่รับประกัน cointegration: ในช่วง Train 2018–2023 คู่ `Gold–Silver` มี return correlation `0.7739` แต่ residual ระดับราคาได้ ADF `p = 0.2254` ไม่ผ่านเกณฑ์ 5% (เมื่อเพิ่ม `Platinum` เข้าตะกร้า Johansen `rank = 1` จึงผ่านที่ ADF `t = −4.3467, p = 0.0004`) · ส่วนหุ้นไทยเทียบ `SET50` หุ้นที่ return correlation สูงกว่าอย่าง `PTT` (`0.7335`, ADF `p = 0.2039`) และ `AOT` (`0.7319`, `p = 0.3038`) ไม่ผ่าน ขณะที่ `CPALL` (`0.6656`) ผ่านที่ `p = 0.0351` ([[marupanthorn-statarb-notebook-2026]] Cell 10, 16–17, 29–31, 45–47)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[marupanthorn-statistical-arbitrage-2025]] | เพิ่ม | นิยาม stationarity และ hypothesis ของ ADF, Johansen, Shapiro–Wilk | p. 6, 16–19 |
| [[popquants-statistical-arbitrage-workshop-2026]] | แย้ง (บางส่วน) | workshop สร้าง pairs ด้วย spread 1:1 และ z-score โดยไม่มีการทดสอบ cointegration ในข้อความที่สกัดได้ | p. 50–51 |
| [[avellaneda-2010-statistical-arbitrage]] | แย้ง (บางส่วน) | ใช้คำว่า cointegration residual แต่คัดกรองด้วย κ ของ OU แทนการทดสอบ unit root | p. 2, 16, 19 |
| [[qureshi-2024-graphical-matching]] | เพิ่ม | ใช้ ADF t-stat ของ residual เป็นคะแนนคู่ · ชี้ว่าการกรอง p-value บนคู่หลักแสนคู่ให้คู่ที่ผ่านโดยบังเอิญหลักพัน | p. 10, 13 |
| [[rad-2016-pairs-trading]] | เพิ่ม | Engle–Granger OLS สองขั้นหลังเรียง SSD บนหุ้นสหรัฐ 1962–2014 ได้ Sharpe หลังต้นทุนเท่า Distance 1:1 (0.35) แต่เด่นช่วงวิกฤต | WP p. 10–11, 17, 27 |
| [[ramos-requena-2020-pair-formation]] | เพิ่ม | ใช้ OLS log-price `p_A = b p_B` เป็นหนึ่งในการคำนวณ `b` เทียบกับ EW และวิธีอื่น · ช่วง 2007–2012 แพ้ EW ในตารางเลือกคู่ด้วย cointegration | p. 5, 14 Table A8 |
| [[shcherbyna-2026-phantom-mean-reversion]] | เพิ่ม | แม้คู่ cointegrated จริง (AR(1) φ=0.95) การคิด P&L rolling OLS จาก Δspread ยังขยาย Sharpe จาก +7.57 เป็น +12.80 (41% เป็นกำไรหลอก) | WP p. 5 Table 2 |
| [[clegg-2018-partial-cointegration]] | เพิ่ม | เสนอ Partial Cointegration (M_t + R_t) และ LRT · ยืนยันว่า OLS CI (CI1/CI2) ไม่ชนะ 1:1 บน S&P 500 1990–2015 | WP p. 5, 10–11, 25–26 |
| [[triantafyllopoulos-2011-dynamic-spreads]] | เพิ่ม | เสนอ Flexible Least Squares (FLS) ประมาณ β_t แบบ recursive เชื่อมกับ Kalman filter และเทียบการเฝ้าระวัง |B_t| < 1 กับ ADF/PP/PO บน XOM–LUV และ GLD–GDX | WP p. 19–23 |
| [[marupanthorn-statarb-notebook-2026]] | ยืนยัน | ตัวอย่างจริง correlation สูงแต่ไม่ cointegrated (Gold–Silver, PTT, AOT เทียบ SET50) · ตะกร้า Johansen Gold–Silver–Platinum ผ่าน ADF p = 0.0004 | Cell 10, 16–17, 29–31, 45–47 |

## ข้อมูลที่ขัดกัน
- จำเป็นต้องทดสอบ cointegration ก่อนเทรดคู่หรือไม่: Marupanthorn ให้ทดสอบ ([[marupanthorn-statistical-arbitrage-2025]] p. 16–18) · PopQuants ใช้เหตุผลทางเศรษฐกิจและ rolling z-score แทน ([[popquants-statistical-arbitrage-workshop-2026]] p. 18, 50–51) รายละเอียดใน [[statistical-arbitrage]]
  · แนวที่สาม: [[avellaneda-2010-statistical-arbitrage]] เรียก residual ว่า "cointegration residual" แต่ตรวจด้วยความเร็วการกลับ (κ) และ goodness-of-fit ของ OU ไม่ใช้ ADF / Johansen (p. 16, 19)

## คำถามที่ยังเปิด
- กรองคู่จำนวนมากด้วย heuristic p-value (p. 19) ทำให้เกิด multiple testing แค่ไหน และควรนับเป็น trial อย่างไรตามกติกาของ pack quant (interpretation เรา)
  · ตอบได้บางส่วน: [[qureshi-2024-graphical-matching]] ประมาณว่า p < 0.01 บน 125,000 คู่ให้ false positive ราว 1,250 คู่ (p. 10) แต่ไม่ได้เสนอวิธีแก้ multiple testing ยังเหลือคำถามเรื่องการนับ trial

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[mean-reversion]] · [[pair-selection]]
