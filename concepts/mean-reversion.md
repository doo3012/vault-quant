---
type: concept
title: "Mean reversion (OU process, half-life)"
summary: "process ที่ดึงกลับสู่ค่าเฉลี่ย · รูป AR(1) / Ornstein–Uhlenbeck · วัดความเร็วด้วย half-life และจำนวนครั้งที่ตัดค่าเฉลี่ย"
aliases: ["mean-reverting process", "Ornstein-Uhlenbeck", "OU process", "half-life", "AR(1)"]
model: "claude-opus-5-5"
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
- half-life ประมาณจาก regression Δε_t = α + βε_{t−1} + η_t แล้วใช้ ln(2) / (−ln(1 + β)) ([[marupanthorn-statistical-arbitrage-2025]] p. 21)
- จำนวนครั้งที่ AR(1) ตัดค่าเฉลี่ยต่อหน่วยเวลาประมาณ (1/π)·arccos(ϕ): ϕ ใกล้ 0 ตัดบ่อย ϕ ใกล้ 1 ตัดน้อย ([[marupanthorn-statistical-arbitrage-2025]] p. 20)
- ผู้บรรยายจัด pairs trading เป็น "ขั้นแรก" ของ mean reversion process ([[marupanthorn-statistical-arbitrage-2025]] p. 7 interpretation ผู้เขียน)
- การกลับสู่ค่าเฉลี่ยขึ้นกับสาเหตุของความเบี่ยง: แรงขายชั่วคราว (ถูกถอนเงิน, rebalance) อาจกลับ แต่ถ้าพื้นฐานเปลี่ยน spread อาจไปอยู่ระดับใหม่ถาวร z-score สูงบอกแค่ว่าเบี่ยงมาก ไม่ได้บอกว่าจะกลับ
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 10–11, 23, 37 (OCR) interpretation ผู้เขียน)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[marupanthorn-statistical-arbitrage-2025]] | เพิ่ม | สูตร AR(1)/OU, half-life และ mean crossing | p. 7–8, 20–21 |
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | mean reversion เป็นสมมติฐาน ไม่ใช่สิ่งแน่นอน: spread อาจไปสู่ equilibrium ใหม่เมื่อพื้นฐานเปลี่ยน | p. 10–11, 17, 37 (OCR) |

## ข้อมูลที่ขัดกัน
- ภายในเอกสารเดียว: p. 13 เขียน error แบบ mean-reverting เป็น ϵ_t = θ(µ − ϵ_{t−1}) + η_t ไม่ใช่รูป Δϵ_t แบบ p. 21
  ([[marupanthorn-statistical-arbitrage-2025]] p. 13, 21 interpretation เรา) ยังไม่เลือกว่ารูปไหนคือความตั้งใจของผู้บรรยาย

## คำถามที่ยังเปิด
- สูตร mean crossing (p. 20) ต้องการเงื่อนไขการแจกแจงของ η หรือไม่ สไลด์ไม่ได้ระบุที่มา

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[cointegration]]
