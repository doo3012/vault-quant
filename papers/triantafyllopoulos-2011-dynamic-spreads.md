---
type: paper
citekey: triantafyllopoulos-2011-dynamic-spreads
title: "Dynamic modeling of mean-reverting spreads for statistical arbitrage"
authors: ["Kostas Triantafyllopoulos", "Giovanni Montana"]
year: 2011
journal: "Computational Management Science"
volume: 8
issue: "1-2"
pages: "23-49"
doi: "10.1007/s10287-009-0105-8"
url: "https://doi.org/10.1007/s10287-009-0105-8"
working_paper: "arXiv:0808.1710v3 [q-fin.ST] (2009-05-19)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เสนอโมเดล Bayesian Time-Varying AR(1) state-space พร้อม discount factors สำหรับติดตามการกลับสู่ค่าเฉลี่ย (|B_t| < 1) ของ spread แบบออนไลน์โดยไม่ต้องใช้ EM ซ้ำ และแนะนำ Flexible Least Squares (FLS) สำหรับประมาณ β_t แบบ recursive · ไม่มีผล backtest หรือตัวเลขกำไรเลย มีเพียงจำลองและตัวอย่างติดตาม 2 คู่ (XOM–LUV, GLD–GDX) จึงเป็นเครื่องมือเฝ้าระวัง/stop-loss มากกว่าหลักฐานสำหรับ H-001"
model: "Gemini 4 Neon"
tags: [paper, statistical-arbitrage, mean-reversion, kalman-filter, state-space]
created: 2026-12-02
---

# Dynamic modeling of mean-reverting spreads for statistical arbitrage

> อ่านจากฉบับ working paper (`raw/pdf/triantafyllopoulos-2011-dynamic-spreads-wp.pdf` · 37 หน้า · `arXiv:0808.1710v3 [q-fin.ST]` ลงวันที่ 19 พฤษภาคม 2009 · sha256 `1bee8af70b80`)
> · **basis: working paper** ฉบับตีพิมพ์คือ *Computational Management Science* 8(1–2), 23–49 (2011) ซึ่งยังไม่ได้อ่าน ตัวเลขและรายละเอียดอาจต่างจากฉบับตีพิมพ์

## สรุป 3 บรรทัด
- ขยายโมเดล state-space ของ Elliott et al. (2005) เป็น **Bayesian Time-Varying AR(1) (TVAR(1))** `y_t = A_t + B_t y_{t−1} + ε_t` ที่มีอัลกอริทึมกรองแบบออนไลน์ด้วย discount factors `(δ_1, δ_2)` ให้ค่าประมาณและช่วงความเชื่อมั่นแบบ Student-t โดยไม่ต้องรัน EM วนซ้ำ (p. 1, 8–14)
- แสดงเงื่อนไข mean reversion ออนไลน์ (Theorem 1: `|B_t| < 1`) และการลู่เข้าของ covariance (Theorem 2: `δ_j < φ_j^2`) พร้อมเสนอ **Flexible Least Squares (FLS)** เป็นตัวประมาณ `β_t` แบบ recursive ที่มีพารามิเตอร์ลงโทษความเปลี่ยนแปลง `μ` (เชื่อมเชิงพีชคณิตกับ Kalman filter) (p. 9, 16, 19–20)
- **ไม่มีผล backtest หรือผลตอบแทนกลยุทธ์เลย** (ผู้เขียนระบุชัดว่าอยู่นอกขอบเขตของ paper, p. 4) มีเพียงการจำลองและตัวอย่างติดตามความเสถียรของ spread 2 คู่ (XOM–LUV และ GLD–GDX) จึงใช้เป็นแนวทางสร้างตัวประมาณ FLS และกฎ stop-loss ออนไลน์ได้ แต่ไม่ใช่หลักฐานว่า dynamic `β` ชนะ 1:1 (p. 4, 21–23)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | โจทย์หลัก: แก้ข้อจำกัดของ state-space พารามิเตอร์คงที่และอัลกอริทึม EM ของ Elliott et al. (2005) ที่ต้องเลือกขนาด window `N`, คำนวณช้าเมื่อรันใหม่ทุกจุด และไม่ให้ความไม่แน่นอนของพารามิเตอร์ | fact | p. 3–4, 7–8 |
| 2 | เสนอโมเดล TVAR(1) สำหรับ spread `y_t` ที่สร้างไว้แล้ว: `y_t = A_t + B_t y_{t−1} + ε_t` โดย `A_t = φ_1 A_{t−1} + ν_{1t}` และ `B_t = φ_2 B_{t−1} + ν_{2t}` · เขียนในรูป state-space และใช้ conjugate prior `θ_1|σ^2 ~ N_2(m_1, σ^2 P_1)`, `σ^2 ~ IG(n_1/2, d_1/2)` ทำให้ posterior ของ `θ_t|y^t` เป็น Student-t พร้อมช่วงความเชื่อมั่นปิดรูป | fact | p. 8–9 Eq. (5)–(7), p. 11–12 Eq. (9) |
| 3 | Theorem 1 (เงื่อนไข mean reversion): เมื่อ `|φ_1|, |φ_2| < 1` และ `V_t` มีขอบเขต `{y_t}` จะกลับสู่ค่าเฉลี่ยถ้า `|B_t| < 1` สำหรับทุก `t ≥ t_0` · จึงเฝ้าดู `|B̂_t| < 1` แบบออนไลน์พร้อม credible band เพื่อตรวจจับตอนที่ spread เลิก mean-revert ได้ | fact | p. 9–10, 13 |
| 4 | อัลกอริทึมออนไลน์ (Eq. 10) ใช้ component discount factors `(δ_1, δ_2)` กำหนดวิวัฒนาการความแปรปรวน `V_t` โดยตรง (ถ้า `δ = 1` คือพารามิเตอร์คงที่) · Theorem 2 พิสูจน์ว่า posterior covariance `P_t` ลู่เข้าค่าคงที่แบบ geometric เมื่อ `δ_j < φ_j^2` และความแปรปรวนของ `σ^2` ลู่เข้าศูนย์ | fact | p. 13–17 Eq. (10), Thm. 2 |
| 5 | สำหรับการประมาณ hedge ratio `β_t` แบบปรับตามเวลา (Section 4.5): เสนอ **Flexible Least Squares (FLS)** (Kalaba & Tesfatsion 1988 อ้างผ่าน paper นี้) ลดฟังก์ชันต้นทุน `Σ(p_t^{(1)} − β_t p_t^{(2)})^2 + μ Σ(β_{t+1} − β_t)^2` พร้อมสูตรอัปเดต recursive ที่เชื่อมเชิงพีชคณิตกับ Kalman filter · เมื่อ `μ → ∞` จะกลับไปเป็น OLS ปกติ | fact | p. 19–20 Eq. (11)–(13) |
| 6 | การจำลอง (Section 5.1): เมื่อระดับ equilibrium ของ spread กระโดดที่ `t = 1500` หรือ `B_t` กระโดดจาก 0.25 เป็น 1.0 โมเดลคงที่ (`δ_2 = 1`) จับการสูญเสีย mean reversion ไม่ได้ ส่วนโมเดลเวลาแปรผัน (`δ_2 = 0.98`) ตรวจจับการเปลี่ยนระบอบได้เกือบเรียลไทม์ (แม้ประมาณค่า `B_t` แม่นยำจำกัด) | fact | p. 20–21, 32–33 Figs. 1–2 |
| 7 | ตัวอย่างหุ้นจริงคู่ที่ 1 — XOM กับ LUV (23 มี.ค. 1980 – 6 ส.ค. 2008) สร้าง spread ด้วย FLS ที่ `μ` สูงมาก (ใกล้ OLS): posterior `|B̂_t| < 1` ถึงวันที่ 8 พ.ย. 2004 แล้วหลุด · ทดสอบทั้งช่วง 1980–2008 ทั้ง ADF/PP/PO ไม่ปฏิเสธ unit root (p = 0.246, 0.219, 0.15) แต่ช่วงถึง 8 พ.ย. 2004 PP (0.013) และ PO (0.024) ปฏิเสธ ขณะที่ ADF (0.139) ยังไม่ปฏิเสธ | fact | p. 21–22, 34–35 Figs. 3–4 |
| 8 | ตัวอย่างหุ้นจริงคู่ที่ 2 — GLD กับ GDX (23 พ.ค. 2006 – 6 ส.ค. 2008): ระบบชี้ว่า mean-revert ช่วง 19 ก.ค. 2006 – 17 ธ.ค. 2007 ซึ่งสอดคล้องกับทั้งสามการทดสอบ ADF (0.0201), PP (0.013) และ PO (0.012) | fact | p. 22–23, 36–37 Figs. 5–6 |
| 9 | paper **ไม่มีการทดสอบ backtest กลยุทธ์เทรดใดๆ** ผู้เขียนระบุชัดใน Introduction ว่าการประเมินกลยุทธ์เทรดเชิงประจักษ์อยู่นอกขอบเขตของงานนี้ | fact | p. 4 |
| 10 | ผู้เขียนตีความว่ากรอบ TVAR(1) ออนไลน์เหมาะสำหรับเฝ้าระวังการพังทลายของ mean reversion เพื่อสร้างกฎ stop-loss และเสริมจุดอ่อนด้าน power ของการทดสอบ unit root แบบดั้งเดิม | interpretation (ของผู้เขียน) | p. 4, 19, 24 |
| 11 | จุดผิดพลาดและข้อควรระวังในต้นฉบับ arXiv v3: (ก) หน้า 22 และ Fig. 3 พิมพ์ `φ_2 = 99839` และหน้า 23 / Fig. 6 พิมพ์ `φ_2 = 99` ซึ่งขาด `0.` เพราะ Theorem 1 บังคับ `|φ_2| < 1` (ข) หน้า 22–23 อ้างการหา `(φ, δ)` ด้วย maximum likelihood บนข้อมูลทั้งชุด (in-sample) และอ้างเลขสมการ `(11)` ผิด (Eq. 11 คือ FLS ไม่ใช่ log-likelihood หน้า 14) (ค) หน้า 18 เขียนทิศทางสัญญาณว่าถ้า `y_t > x̂_t` ให้เปิด long และ `y_t < x̂_t` ให้เปิด short ซึ่งกลับทิศกับความหมายปกติของ mean reversion ที่ขายเมื่อราคาสูงกว่าสถานะสมดุล | interpretation (ของเรา) | p. 14, 18, 20, 22–23, 34, 37 |
| 12 | นัยสำคัญต่อ [[H-001]]: paper ไม่ได้พิสูจน์ว่า dynamic `β_t` หรือ state-space ทำกำไรดีกว่า 1:1 แต่ให้สองเครื่องมือที่เป็นประโยชน์กับงานวิจัยคือ (ก) สูตร **FLS (`β_t` แบบ penalized recursive)** ที่คุมความเร็วการเปลี่ยน `β_t` ได้ด้วยพารามิเตอร์เดียว `μ` ซึ่งเทียบกับ Kalman random-walk hedge ได้ตรง (และถ้าใช้ต้องคิด P&L จากขาหุ้นตาม [[shcherbyna-2026-phantom-mean-reversion]]) และ (ข) ตัวเฝ้าดู `|B̂_t| < 1` สำหรับปิดสถานะเมื่อคู่เลิก mean-revert (แนวเดียวกับไอเดียกฎปิดสถานะของ [[H-006]]) | interpretation (ของเรา) | p. 9, 13, 19–20 |

เลขหน้า: WP p. = pdf page (หน้า 1–37)

## วิธีการ (data, universe, period, signal)
- **โมเดลหลัก:** Bayesian TVAR(1) state-space บน spread `y_t` พร้อม component discounting `(δ_1, δ_2)` และ prior `m_1 = (0,0)'`, `P_1 = 1000 I_2`, `n_1 = 3`, `d_1 = 1` (p. 9, 13–14, 17–18, 32)
- **โมเดล `β_t`:** Flexible Least Squares (FLS) ลด `Σ(p_t^{(1)} − β_t p_t^{(2)})^2 + μ Σ(β_{t+1} − β_t)^2` · ในตัวอย่างข้อมูลจริงตั้ง `μ` สูงมาก (ใกล้ OLS แบบ recursive) (p. 20–21)
- **ข้อมูลตัวอย่าง (ไม่ใช่ backtest):** ราคาปิดรายวัน 2 คู่ — XOM–LUV (23 มี.ค. 1980 – 6 ส.ค. 2008) และ GLD–GDX (23 พ.ค. 2006 – 6 ส.ค. 2008) · ปรับ `(φ_1, φ_2, δ_1, δ_2)` ด้วย MLE บนข้อมูลทั้งชุด (p. 21–23)
- **สัญญาณ / ต้นทุน / พอร์ต:** ไม่มีการรัน backtest หรือคิดต้นทุนใน paper (p. 4, 18–19)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-001]] ใน [[statarb-research]] แบบ **เครื่องมือ (methodology)** ไม่ใช่หลักฐานผลตอบแทน:
  - ปิด checklist ข้อ "ingest paper เรื่องการประมาณ hedge ratio แบบอื่น (Kalman filter ใน `reading-list.md`)" คู่กับ [[clegg-2018-partial-cointegration]] โดยทำให้เห็นความต่างชัดระหว่าง state-space 2 สาย: **Clegg & Krauss** คง `β` แล้วใช้ Kalman แยก `M_t + R_t` ส่วน **Triantafyllopoulos & Montana** ใช้ Bayesian Kalman ติดตามพารามิเตอร์ AR(1) `(A_t, B_t)` ของ spread และเสนอ **FLS** สำหรับปรับ `β_t` แบบ recursive
  - ถ้า [[H-001]] จะทดสอบ dynamic `β_t` สูตร **FLS (Eq. 12–13 p. 20)** เรียบง่ายและปรับความหนืดด้วยพารามิเตอร์เดียว `μ` (เทียบได้กับ state noise `δ` ของ Kalman ใน [[shcherbyna-2026-phantom-mean-reversion]]) แต่ต้องเลือก `μ` บน in-sample และคิด P&L จากขาหุ้นจริงเท่านั้น
  - ตัวเฝ้าระวัง `|B̂_t| < 1` (พร้อมช่วงความเชื่อมั่น 95%) เป็นแนวคิด stop-loss เชิงสถิติที่น่าสนใจสำหรับต่อยอดในอนาคต

## Open questions
- ฉบับตีพิมพ์ใน *Computational Management Science* 8(1–2), 23–49 (2011) มีการแก้พิมพ์ผิดเรื่อง `φ_2` (`99839`, `99`), ทิศทางสัญญาณหน้า 18 หรือเพิ่มผล backtest หรือไม่
- FLS ที่มีค่า `μ` ปานกลาง (ยอมให้ `β_t` ปรับตามเวลา) เมื่อคิด P&L จากขาหุ้นจริงและรวมต้นทุนปรับ `β_t` จะสู้ OLS คงที่หรือ 1:1 บน out-of-sample ได้หรือไม่

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[mean-reversion]] · [[cointegration]]
- บทความ: [[triantafyllopoulos-2011-dynamic-spreads-explained]]
- hypothesis: [[H-001]]
