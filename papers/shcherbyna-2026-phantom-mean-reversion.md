---
type: paper
citekey: shcherbyna-2026-phantom-mean-reversion
title: "Phantom Mean Reversion: How Rolling Hedge Ratios Manufacture Profits in Pairs-Trading Backtests"
authors: ["Rostyslav Shcherbyna"]
year: 2026
journal: "Zenodo"
doi: "10.5281/zenodo.24561374"
url: "https://doi.org/10.5281/zenodo.24561374"
working_paper: "Zenodo working paper (November 2026 · Version DOI 10.5281/zenodo.24561375)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "พิสูจน์ทางพีชคณิตและจำลองว่า backtest ที่ประมาณ rolling / EWMA / Kalman hedge ratio แล้วคิด P&L จาก Δspread จะสร้างกำไรหลอก (phantom P&L = −q_{t−1}(Δβ_t x_t + Δα_t)) แม้ไม่มี look-ahead และแม้บนคู่ random walk อิสระ (median Sharpe +4.4 ถึง +14.8 เทียบ tradable ~0) · แนะนำสองด่านตรวจสำหรับ H-001: คิด P&L จากขาหุ้นจริง และรัน random-walk null test"
model: "Gemini 4 Neon"
tags: [paper, statistical-arbitrage, pairs-trading, hedge-ratio, backtest]
created: 2026-12-02
---

# Phantom Mean Reversion: How Rolling Hedge Ratios Manufacture Profits in Pairs-Trading Backtests

> อ่านจากฉบับ working paper บน Zenodo (`raw/pdf/shcherbyna-2026-phantom-mean-reversion-wp.pdf` · 8 หน้า · พฤศจิกายน 2026 · sha256 `54c11995b56c`)
> · **basis: working paper** เป็นงานของนักวิจัยอิสระที่เผยแพร่บน Zenodo (ยังไม่ผ่าน peer review วารสาร) แต่บทพิสูจน์ใน Proposition 1 เป็นพีชคณิตแม่นตรงที่ตรวจได้ด้วยตัวเอง และผู้เขียนเปิดซอร์สโค้ดจำลองทั้งหมดภายใต้สัญญาอนุญาต MIT

## สรุป 3 บรรทัด
- แสดงเอกลักษณ์ทางพีชคณิต (Proposition 1) ว่าเมื่อ spread นิยามด้วย hedge ratio ที่ประมาณซ้ำตามเวลา `s_t = y_t − β_t x_t − α_t` การคิด P&L เป็น `q_{t−1}(s_t − s_{t−1})` จะต่างจาก P&L ที่เทรดได้จริง `q_{t−1}(Δy_t − β_{t−1}Δx_t)` อยู่เท่ากับพจน์หลอก `−q_{t−1}(Δβ_t x_t + Δα_t) = q_{t−1}(s_t − ê_t)` ซึ่งไม่ใช่ look-ahead bias และเกิดแม้ใช้ข้อมูลย้อนหลังล้วนๆ (p. 1–2)
- บนคู่ Gaussian random walk อิสระ 400 คู่ (5,000 แท่ง, ไร้ต้นทุน) กฎ z-score ที่คิด P&L แบบ `Δspread` ให้ median annualized Sharpe (รายชั่วโมง) **+4.39 ถึง +14.81** และเป็นบวกครบ 100% ทุกคู่ทุก window (`w = 30..500`) ขณะที่ P&L จากขาหุ้นจริงมี median Sharpe อยู่ที่ −0.07 ถึง +0.13 (บวก 48–55%) · ปรากฏการณ์นี้เกิดกับ EWMA OLS และ Kalman filter ด้วย รวมถึงขยาย Sharpe ของคู่ที่ cointegrated จริงจาก +7.57 เป็น +12.80 (41% เป็นกำไรหลอก) (p. 3 Table 1, p. 5 Table 2)
- เสนอสองด่านตรวจที่จำเป็นโดยตรงต่อสคริปต์ของ [[H-001]]: (1) คำนวณ P&L จากจำนวนหน่วยของแต่ละขาคูณการเปลี่ยนแปลงราคาขาหุ้นจริงเสมอ และ (2) รันโค้ดกลยุทธ์เดิมบนคู่ independent random walk (null test) ซึ่งต้องได้ Sharpe ใกล้ศูนย์ (p. 6)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ถ้า `s_t = y_t − β_t x_t − α_t` แล้วคิด P&L เป็น `PnL_booked = q_{t−1}(s_t − s_{t−1})` ขณะที่ P&L ที่เทรดได้จริงคือ `PnL_tradable = q_{t−1}(Δy_t − β_{t−1}Δx_t)` ผลต่างแม่นตรงคือ `−q_{t−1}(Δβ_t x_t + Δα_t) = q_{t−1}(s_t − ê_t)` โดย `ê_t` คือ residual ภายใต้ `(α_{t−1}, β_{t−1})` | fact | p. 1–2 Eq. (1)–(5), Prop. 1 |
| 2 | กลไกที่ทำให้พจน์หลอกเป็นบวกอย่างเป็นระบบ: การฟิตใหม่ ณ เวลา `t` ดึง residual `s_t` เข้าหาศูนย์เมื่อเทียบกับ `ê_t` (สำหรับ OLS ที่เพิ่มหนึ่งจุดคือ `s_t = (1 − h_t)ê_t`) เมื่อถือ short (`q_{t−1} = −1`) ตอน residual สูง จะได้ `s_t − ê_t < 0` ทำให้ `q_{t−1}(s_t − ê_t) > 0` · ในการจำลอง `w = 100` ค่าความชันของ `s_t` บน `ê_t` คือ 0.970 จึงดูดราว 3% ของ residual เข้าเป็นกำไรหลอกทุกแท่ง | fact | p. 2–3 |
| 3 | ปรากฏการณ์นี้ต่างจาก look-ahead bias (เพราะทุกค่าประมาณเป็น causal ใช้ข้อมูลถึง `t` เท่านั้น) ต่างจาก spurious regression และต่างจาก backtest overfitting (เกิดแม้ใช้พารามิเตอร์ชุดเดียว) | fact | p. 2 |
| 4 | จำลองบนคู่ Gaussian random walk อิสระ 400 คู่ (5,000 แท่ง, SD 0.01, เปิด ±2 ปิด 0.5, ไม่คิดต้นทุน, annualize รายชั่วโมง `√8760`): Rolling OLS `w = 30, 60, 100, 250, 500` ได้ booked median SR = **+14.81, +11.53, +9.27, +5.98, +4.39** (บวก 100% ทุกคู่) เทียบ tradable SR = **−0.05, −0.07, −0.01, −0.01, +0.13** (บวก 48–55%) สัดส่วน phantom share = 0.98–1.02 | fact | p. 3 Table 1 |
| 5 | เกิดกับตัวประมาณ dynamic hedge อื่นด้วยบน random walk อิสระ 400 คู่: EWMA OLS (half-life 50 / 250) ได้ booked SR +6.17 / +3.29 เทียบ tradable −0.08 / +0.05 · Kalman filter (`δ = 10^{-5}`) ได้ booked SR +12.67 เทียบ tradable +0.13 (ส่วน `δ = 10^{-4}, 10^{-3}` ตัวกรองตามราคาเร็วเกินจน z-score ไม่ถึงเกณฑ์เปิดเทรดเลย) | fact | p. 5 Table 2 |
| 6 | บนคู่ที่ cointegrated จริง (`y_t = x_t + e_t` โดย `e_t` เป็น AR(1) ค่า `φ = 0.95`): Rolling OLS `w = 100` ได้ tradable SR +7.57 แต่ booked SR พองเป็น +12.80 (phantom share 41%) · ที่ `w = 500` พองจาก +8.79 เป็น +9.84 (phantom share 11%) | fact | p. 5 Table 2 |
| 7 | กรณีศึกษาส่วนตัวของผู้เขียนบนคริปโทฯ รายชั่วโมงเทียบ BTC: การคิดแบบ `Δspread` ให้ Sharpe +3.01 / +2.92 / +2.56 และผ่านเครื่องมือตรวจสถิติเดิม แต่เมื่อคำนวณใหม่จากขาหุ้นจริงตกเป็น −1.95 / −2.15 / −2.94 (gross −0.94, OOS −3.07) · ผู้เขียนระบุเองว่าข้อมูลเป็นส่วนตัว ทำซ้ำไม่ได้ จึงเป็นเพียงภาพประกอบ ไม่ใช่หลักฐาน | fact | p. 5, 7 |
| 8 | เสนอสองด่านตรวจ: (1) re-derive P&L จากตารางจำนวนหน่วยและราคาของแต่ละขา (`accounting_mismatch` ถ้าต่างเกิน 5%) และ (2) random-walk null test รันโค้ดเดิมบนคู่ random walk อิสระ ซึ่งต้องได้ Sharpe ใกล้ศูนย์ · นอกจากนี้การล็อก hedge ratio คงที่ตลอดอายุเทรดทำให้ `Δβ_t = Δα_t = 0` และลบพจน์หลอกออกได้ | fact | p. 6 |
| 9 | ผู้เขียนชี้ว่าด่านตรวจทางสถิติบนอนุกรมผลตอบแทน (เช่น Deflated Sharpe Ratio, multiple-testing correction, bootstrap CI) จับข้อผิดพลาดนี้ไม่ได้เพราะอนุกรมผลตอบแทนผิดตั้งแต่ก่อนเข้าสถิติ และความเรียบของกราฟกำไรเองคืออาการของ bug | interpretation (ของผู้เขียน) | p. 5–6 |
| 10 | ผู้เขียนเปิดเผยผลประโยชน์ทับซ้อนว่าตนเองเป็นผู้พัฒนาเครื่องมือโอเพนซอร์ส Monte-Neo (MIT) ที่กล่าวถึงใน Section 6 และระบุข้อจำกัดว่าการจำลองใช้ Gaussian random walk รายชั่วโมง ไร้ต้นทุน ในหน่วย log-price จึงบอกทิศทางและขนาดเชิงอันดับ ไม่ใช่ขนาดในตลาดจริง | fact | p. 7 |
| 11 | บทพิสูจน์ Proposition 1 ตรวจด้วยพีชคณิตแล้วถูกต้องแม่นตรง และใช้กับหุ้นจริงได้ทันที: ใน [[H-001]] ถ้าทดสอบ rolling OLS หรือ Kalman filter ต้องคำนวณผลตอบแทนจากน้ำหนักแต่ละขา ณ `t−1` คูณผลตอบแทนหุ้นวัน `t` (`w_{Y,t−1} r_{Y,t} + w_{X,t−1} r_{X,t}`) ห้ามคิดจาก `q_{t−1} Δs_t` และควรเพิ่ม random-walk null test เป็น unit test ของ `test_script` | interpretation (ของเรา) | p. 2, 6 |
| 12 | ข้อสังเกตเพิ่มสำหรับ [[H-001]] เรื่อง Kalman filter: Table 2 (p. 5) ชี้ว่าถ้า state noise `δ` ใหญ่ไป (`10^{-4}, 10^{-3}`) Kalman filter จะปรับ `(α_t, β_t)` ตามการเบี่ยงของราคาเร็วเกินจน innovation z-score ไม่เคยข้ามเกณฑ์เปิดเทรด — เป็น trade-off สำคัญที่ต้องกำหนด `δ` ล่วงหน้าบน in-sample ถ้าใช้ Kalman ใน H-001 | interpretation (ของเรา) | p. 5 Table 2 |

เลขหน้า: WP p. = pdf page (หน้า 1–8)

## วิธีการ (data, universe, period, signal)
- **บทพิสูจน์:** แยกพจน์พีชคณิตแม่นตรง (Proposition 1, p. 2) ไม่ขึ้นกับชนิดตัวประมาณ
- **การจำลอง:** คู่ Gaussian random walk อิสระ 400 คู่ × 5,000 แท่ง (SD 0.01) seed `20261015` · และคู่ cointegrated AR(1) (`φ = 0.95`) 400 คู่ · warm-up 250 แท่งใน Table 2 · ไร้ต้นทุน · annualize รายชั่วโมง (`√8760`) · วัด P&L ในหน่วย log-price ต่อ 1 หน่วยของ `y` (p. 3, 5, 7)
- **ตัวประมาณ hedge ratio ที่ทดสอบ:** Rolling OLS (`w ∈ {30, 60, 100, 250, 500}`), EWMA OLS (half-life 50, 250), Kalman filter (`δ ∈ {10^{-5}, 10^{-4}, 10^{-3}}`, obs variance `10^{-4}`) (p. 3, 5)
- **สัญญาณ:** z-score = `s_t / σ̂_t` เปิดที่ ±2 ปิดเมื่อ `|z_t| < 0.5` (p. 3)

## ใช้กับงานเราอย่างไร
- สำคัญระดับ **บังคับ** ต่อการเขียน `test_script` ของ [[H-001]] และโปรโตคอลร่วมใน [[statarb-research]]:
  - **กฎบัญชี P&L:** ห้ามคำนวณผลตอบแทนของกลยุทธ์ rolling `β` หรือ Kalman filter จาก `q_{t−1}(s_t − s_{t−1})` ต้องคำนวณจากตำแหน่งถือจริงในแต่ละขาคูณผลตอบแทนของขาหุ้นนั้น และหักต้นทุนเมื่อปรับน้ำหนัก `β` ระหว่างถือสถานะด้วย (หรือล็อก `β` คงที่ตลอดอายุเทรด)
  - **ด่านตรวจอัตโนมัติ (unit test):** ก่อนรัน experiment จริงของ [[H-001]] ให้รัน `test_script` เดิมบนคู่ independent random walk (null test) เพื่อยืนยันว่า median Sharpe ใกล้ศูนย์ ไม่ใช่ผลจาก accounting artifact
  - **เสริมบทบาทของ `reviewer`:** งานนี้เตือนว่าการตรวจแค่ผลตอบแทนสรุป (HAC / block bootstrap ในโปรโตคอล v1 ข้อ 9) ไม่สามารถจับ accounting bug ใน backtest ได้ ต้องตรวจสมการคำนวณ P&L จากขาหุ้นโดยตรง

## Open questions
- เมื่อปรับ `β_t` ทุกวันระหว่างถือสถานะ (dynamic hedge rebalancing) ต้นทุนการปรับขนาดขา `|Δβ_t|` กินผลตอบแทนของ rolling OLS / Kalman filter ไปเท่าไรเมื่อเทียบกับการล็อก `β` คงที่ตลอดอายุเทรด (paper นี้จำลองแบบไร้ต้นทุน)
- paper เป็น working paper ที่ยังไม่ผ่าน peer review วารสาร แม้พีชคณิตของ Proposition 1 จะแม่นตรงและตรวจได้เอง แต่ตัวเลขจำลองใน Table 1–2 เราอ้างตามรายงานของ paper โดยยังไม่ได้รัน `phantom_mr_sim.py` ซ้ำเอง

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[look-ahead-bias]] · [[cointegration]]
- บทความ: [[shcherbyna-2026-phantom-mean-reversion-explained]]
- hypothesis: [[H-001]]
