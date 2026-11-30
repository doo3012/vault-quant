---
type: concept
title: "Statistical Arbitrage (StatArb)"
summary: "StatArb คือการสร้างพอร์ตที่มูลค่าเป็น spread แบบ stationary แล้วเทรดเมื่อ spread เบี่ยงจากค่าเฉลี่ย · รวมรูปแบบ pairs, cash-and-carry, funding rate, crack spread, latency"
aliases: ["StatArb", "stat arb", "pairs trading", "pair trading", "สถิติอาร์บิทราจ"]
model: "claude-opus-5-5"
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
- ยังไม่มี source ใน vault ที่รายงานผล backtest ของกลยุทธ์เหล่านี้

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[marupanthorn-statistical-arbitrage-2025]] | เพิ่ม | นิยาม สูตรทั่วไป taxonomy 5 มิติ และกรณีศึกษา 4 แบบ (ไม่มีผล backtest) | p. 10–12, 22–28, 44–71 |

## ข้อมูลที่ขัดกัน
- ภายในเอกสารเดียว: ทิศทางของ crack spread trade ใน p. 67 ขัดกับสูตรในหน้าเดียวกันและกับ p. 68 ([[marupanthorn-statistical-arbitrage-2025]] p. 67–68 interpretation เรา)

## คำถามที่ยังเปิด
- ต้นทุนการเทรดและ slippage กินกำไรแต่ละรูปแบบเท่าไร ต้อง ingest เอกสารที่มีผลทดสอบจริง
- latency arbitrage นิยามเป็นราคาเดียวกันต่างเวลา (p. 22) หรือหุ้นเดียวกันต่างตลาด (p. 46–47)

## เกี่ยวข้องกับ
- [[cointegration]] · [[mean-reversion]]
- [[marupanthorn-statistical-arbitrage-2025-explained]]
