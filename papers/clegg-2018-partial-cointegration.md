---
type: paper
citekey: clegg-2018-partial-cointegration
title: "Pairs trading with partial cointegration"
authors: ["Matthew Clegg", "Christopher Krauss"]
year: 2018
journal: "Quantitative Finance"
volume: 18
issue: 1
pages: "121-138"
doi: "10.1080/14697688.2017.1370122"
url: "https://doi.org/10.1080/14697688.2017.1370122"
working_paper: "FAU Discussion Papers in Economics No. 05/2016 (2016-05-04 · EconStor hdl:10419/140632)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เสนอ Partial Cointegration (PCI) แยก spread X_2 − βX_1 เป็นส่วนกลับสู่ค่าเฉลี่ย M_t (AR1) + random walk R_t ด้วย state-space/Kalman filter (โดย β คงที่ตลอดงวด) · บน S&P 500 point-in-time 1990–2015 หลังต้นทุน 5 bps PCI ได้ 12.34%/ปี (Sharpe 1.11) ชนะ GGR 1:1 (−0.55) และ OLS CI (−0.24/−0.37) ขาด · แต่กำไรกระจุกช่วง 1990–2001 และวิกฤต 2008–2009 ส่วนปี 2010–2015 ทุกวิธีรวม PCI ติดลบ (−2.76%/ปี, Sharpe −0.57)"
model: "Gemini 4 Neon"
tags: [paper, statistical-arbitrage, pairs-trading, cointegration, kalman-filter]
created: 2026-12-02
---

# Pairs trading with partial cointegration

> อ่านจากฉบับ working paper (`raw/pdf/clegg-2018-partial-cointegration-wp.pdf` · 43 หน้า PDF = FAU Discussion Papers in Economics No. 05/2016 ลงวันที่ 4 พฤษภาคม 2016 · sha256 `2d0b668bdb3e`)
> · **basis: working paper** ฉบับตีพิมพ์คือ *Quantitative Finance* 18(1), 121–138 (2018) ซึ่งยังไม่ได้อ่าน ตัวเลขและรายละเอียดอาจต่างจากฉบับตีพิมพ์

## สรุป 3 บรรทัด
- ผ่อนคลายสมมติฐาน cointegration ดั้งเดิมด้วย **Partial Cointegration (PCI)**: นิยาม `X_{2,t} = βX_{1,t} + W_t` โดยให้ `W_t = M_t + R_t` แยกเป็นส่วนกลับสู่ค่าเฉลี่ย `M_t` (AR(1)) และส่วน permanent shock `R_t` (random walk) ประมาณ `(β, ρ, σ_M, σ_R)` ด้วย MLE ของ Kalman filter (ค่า `β` คงที่ตลอดงวด ใช้ Kalman กรองหา `M_t` แทนการปรับ `β_t`) (WP p. 5–7, 18)
- บนข้อมูล S&P 500 แบบ survivor-bias-free ช่วง ม.ค. 1990 – ต.ค. 2015 (305 งวด, ต้นทุน 5 bps ต่อขา) PCI ทำผลตอบแทนหลังต้นทุน **12.34%/ปี** (excess +9.15%/ปี, **Sharpe 1.11**, Sortino 3.76, MDD 18.83%) ทิ้งห่าง Distance 1:1 (GGR: 1.11%/ปี, Sharpe −0.55) และ OLS Cointegration ทั้งสองแบบ (CI1: 1.61%/ปี, Sharpe −0.24 · CI2: 1.09%/ปี, Sharpe −0.37) (WP p. 13, 25–26 Tables 9, 11)
- แต่เมื่อแยกช่วงเวลา (Table 13) กำไรของ PCI กระจุกตัวมากในยุคก่อน decimalization 1990–2001 (+22.31%/ปี, Sharpe 2.40) และวิกฤตการเงิน 09/2008–12/2009 (+48.94%/ปี, Sharpe 2.61) ขณะที่ช่วง **01/2010–10/2015 ทุกกลยุทธ์ติดลบหลังต้นทุนรวมถึง PCI (−2.76%/ปี, Sharpe −0.57 แย่ที่สุดใน 4 วิธี)** (WP p. 28–29 Table 13)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | โมเดล Partial Cointegration (PCI): `X_{2,t} = βX_{1,t} + M_t + R_t` โดย `M_t = ρM_{t−1} + ε_{M,t}` (AR(1), `|ρ| < 1`) และ `R_t = R_{t−1} + ε_{R,t}` (random walk) · สัดส่วนความแปรปรวนจาก mean reversion คือ `R^2_{MR} = 2σ_M^2 / [2σ_M^2 + (1+ρ)σ_R^2] ∈ [0, 1]` | fact | WP p. 5 Eq. (1)–(2) |
| 2 | พิสูจน์ identifiability ใน Appendix A และประมาณ `(β, ρ, σ_M, σ_R)` ด้วย L-BFGS maximizing Kalman filter likelihood (R package `partialCI`) · ค่า `β` คงที่ตลอดงวด ส่วน Kalman filter ใช้สกัดสถานะซ่อน `M_t` และ `R_t` รายวันด้วย Kalman gain `κ` · การทดสอบ `H_0`: random walk ใช้ Likelihood Ratio Test (LRT) ซึ่งต้องใช้ `n ≈ 1000` (4 ปี) จึงจะมี power ~50% ที่ `σ_M = σ_R = 1, ρ = 0.90` และ 87% ที่ `ρ = 0.80` | fact | WP p. 6–7, 10–11 Tables 5–6, p. 18, 32–35 |
| 3 | ข้อมูลและ universe: S&P 500 point-in-time รายเดือนจาก Datastream (ธ.ค. 1989 – ก.ย. 2015) ใช้ Daily Total Return Index ม.ค. 1990 – ต.ค. 2015 และรวม delisting return · จับคู่เฉพาะใน GICS sector เดียวกัน · 305 งวดซ้อนกัน 6 พอร์ตต่อเดือน · พอร์ตละ 20 คู่ · ต้นทุน 0.05% (5 bps) ต่อหุ้นต่อขา ไม่รวม market impact และไม่รวมค่ายืมหุ้นแยก | fact | WP p. 11–14, 17, 22–23 |
| 4 | เทียบ 4 วิธี: GGR (Distance 1:1, formation 12 ด., SSD, เปิด ±2 ปิด 0), CI1 (OLS β, 12 ด., ADF+Johansen, เปิด ±2 ปิด 0), CI2 (OLS β, 48 ด., PP+PGFF, เปิด ±1 ปิด −0.5, stop-loss 10% — พารามิเตอร์เท่า PCI), PCI (48 ด., LRT 5% ล่าง + `ρ > 0.5` + `R^2_{MR} > 0.5`, เปิด ±1 ปิด −0.5, stop-loss 10%, สัญญาณ `Z_t = M_t/σ`) · CI1/CI2/PCI คัด 20 คู่ด้วย in-sample Sharpe ratio | fact | WP p. 13 Table 8, p. 14–18 |
| 5 | การปรับขนาดขาเทรดสำหรับ CI1/CI2/PCI: อัตราส่วนดอลลาร์คือ `βX_{1,t}/X_{2,t}` โดยจำกัดขาใหญ่สุดไม่เกินมูลค่าพอร์ต `v` (เลียนแบบ Reg T) · ภายใต้ PCI แม้เทรดจะบรรจบ (`M_t` กลับค่าเฉลี่ย) ก็ยังขาดทุนได้หากส่วน random walk `R_t` เคลื่อนสวนทาง | fact | WP p. 17–18 |
| 6 | ผลจำลอง Monte Carlo (5,000 คู่, β = 1): ทั้ง CI2 และ PCI ไม่ทำกำไรเมื่อ `R^2_{MR} < 0.5` · PCI ชนะ CI2 ชัดเมื่อ `R^2_{MR} > 0.5` และ `ρ < 0.9` แต่ข้อได้เปรียบหายไปเมื่อ `ρ → 1` หรือ `R^2_{MR} → 1` · เกณฑ์ที่เหมาะในจำลองคือ `τ_o = 1.0, τ_c = −0.5` | fact | WP p. 19–22 Figs. 1–2 |
| 7 | ผลจริงเต็มช่วง ม.ค. 1990 – ต.ค. 2015 หลังต้นทุน (fully invested capital): GGR 1.11%/ปี (excess −1.80%, **Sharpe −0.55**), CI1 1.61%/ปี (excess −1.31%, **Sharpe −0.24**), CI2 1.09%/ปี (excess −1.82%, **Sharpe −0.37**), **PCI 12.34%/ปี** (excess +9.15%, **Sharpe 1.11**, Sortino 3.76, MDD 18.83%, เบ้ขวา +1.87, 70.3% ของเดือนเป็นบวก) เทียบตลาด MKT 9.60%/ปี (Sharpe 0.43, MDD 50.29%) | fact | WP p. 25–26 Tables 9, 11 |
| 8 | สถิติการเทรดต่อ 6 เดือน: GGR/CI1/CI2 เทรดเฉลี่ยเพียง 1.41–1.66 ครั้งต่อคู่ ถือเฉลี่ย 48–65 วัน อัตราปิดครบ 44–50% · ส่วน PCI เทรดเฉลี่ย **6.48 ครั้งต่อคู่** ถือเฉลี่ย **16.7 วัน** อัตราปิดครบ **88.7%** | fact | WP p. 24–25 Table 10 |
| 9 | Factor regression ของ PCI หลังต้นทุน (310 เดือน): alpha รายเดือน significant ทุกโมเดล — FF3 **0.71%** (p<0.001), FF5 **0.70%** (p<0.001), FF3+Mom+Reversal **0.44%** (p<0.01) · ไม่มี exposure ตลาด significant แต่มี loading บวกแรงกับ **Short-term Reversal (+0.1547, p<0.001)** (`R^2` เพิ่มจาก 1.6% เป็น 9.7%) | fact | WP p. 26–27 Table 12 |
| 10 | ผลแยก 4 ช่วงเวลาหลังต้นทุน (Table 13): (ก) `01/90–03/01` PCI **+22.31%/ปี** (Sharpe 2.40) (ข) `04/01–08/08` PCI **+5.16%/ปี** (Sharpe 0.35; GGR/CI1/CI2 Sharpe ติดลบหมด) (ค) `09/08–12/09` (GFC) PCI **+48.94%/ปี** (Sharpe 2.61, MDD 3.34%) (ง) **`01/10–10/15` ทุกวิธีติดลบหมด** — GGR −0.18% (SR −0.10), CI1 −1.67% (SR −0.34), CI2 −0.56% (SR −0.20), **PCI −2.76%/ปี (SR −0.57, MDD 18.83%)** | fact | WP p. 28–29 Table 13 |
| 11 | ภาระคำนวณสูงมาก: PCI ใช้เวลารันราว **15 วัน** บน CPU 8 hyperthreads เทียบกับ 11 ชั่วโมงสำหรับวิธีอื่น แม้จำกัดคู่เฉพาะใน GICS sector เดียวกันแล้ว | fact | WP p. 14 เชิงอรรถ 4 |
| 12 | ผู้เขียนตีความว่าผลที่ลดลงหลังปี 2010 เกิดจากงานวิจัยและการใช้งาน pairs trading ที่แพร่หลายขึ้นจนตลาดมีประสิทธิภาพมากขึ้น และผลช่วง 1990–2010 ท้าทาย semi-strong market efficiency | interpretation (ของผู้เขียน) | WP p. 28–30 |
| 13 | นัยสำคัญต่อ [[H-001]]: (ก) ยืนยัน [[rad-2016-pairs-trading]] ว่า **OLS β แบบคลาสสิก (CI1, CI2) ไม่ชนะ Distance 1:1 (GGR)** บนหุ้นสภาพคล่องสูง (ทั้งสามวิธีได้ ~0.10–0.15%/เดือน และ Sharpe ติดลบหลังหัก risk-free) (ข) PCI ไม่ได้ใช้ Kalman เพื่อปรับ `β_t` แต่ใช้ **แยก permanent shock `R_t` ออกจาก transient spread `M_t`** โดย `β` คงที่ตลอดงวด (ค) อย่างไรก็ตาม ช่วงยุคใหม่ 2010–2015 PCI ขาดทุนหนักสุดใน 4 วิธี (−2.76%/ปี) และ CI2 กับ PCI ต่างกันทั้งวิธีคัดคู่และตัวสัญญาณ | interpretation (ของเรา) | WP p. 13, 18, 25–29 |
| 14 | ข้อควรระวังเรื่อง look-ahead / execution ในต้นฉบับ: เนื้อความระบุว่าประมาณ `M_t` ณ สิ้นวันเทรด (p. 18) โดยไม่ระบุชัดว่าเลื่อนคำสั่งไปราคาปิดหรือราคาเปิดวันถัดไปหรือไม่ ซึ่งหากเทรดราคาปิดวันเดียวกันจะรับผล short-term reversal / bid-ask bounce เต็มๆ (สอดคล้องกับ reversal loading สูงใน Table 12 และผลยุค pre-decimalization 1990–2001 ที่ +22.3%/ปี) | interpretation (ของเรา) | WP p. 18, 27–28 |

เลขหน้า: **WP p. = pdf page − 2** (pdf page 1 = ปก EconStor, pdf page 2 = ปก FAU, pdf page 3 = หน้าแรก WP ไม่พิมพ์เลข = WP p. 1, pdf page 4 = พิมพ์เลข 2 ... pdf page 43 = พิมพ์เลข 41)

## วิธีการ (data, universe, period, signal)
- **ข้อมูลและ universe:** S&P 500 point-in-time รายเดือนจาก Thomson Reuters Datastream (ธ.ค. 1989 – ก.ย. 2015) · Daily Total Return Indices ม.ค. 1990 – ต.ค. 2015 รวม delisting return · เลือกเฉพาะหุ้นที่เป็นสมาชิกวันสุดท้ายของ formation และไม่มีข้อมูลหาย · จับคู่เฉพาะใน GICS sector เดียวกัน (WP p. 11–14, 17)
- **โครงสร้างงวด:** 305 งวดซ้อนกัน 6 พอร์ตต่อเดือน · trading 6 เดือน · formation 12 เดือน (GGR, CI1) หรือ 48 เดือน (CI2, PCI) · ถือ 20 คู่ต่อพอร์ต (WP p. 13–14)
- **การคัดคู่และ hedge ratio:**
  - GGR: SSD ต่ำสุด · 1:1 equal dollar · เปิด ±2 ปิด 0 (WP p. 15–16)
  - CI1 / CI2: OLS `X_2 = α + βX_1 + W` · คัดด้วย ADF+Johansen (CI1) หรือ PP+PGFF (CI2) แล้วจัดอันดับด้วย in-sample Sharpe (หุ้นละ 1 คู่ที่ดีที่สุดของตัวเอง) · ขนาดขา `βX_1/X_2` cap ที่ `v` (WP p. 14–17)
  - PCI: MLE Kalman filter หา `(β, ρ, σ_M, σ_R)` (β คงที่ตลอดงวด) · คัด LRT 5% ล่าง + `ρ > 0.5` + `R^2_{MR} > 0.5` + in-sample Sharpe · เทรด `Z_t = M_t/σ` เปิด ±1 ปิด −0.5, stop-loss 10% (WP p. 15, 18)
- **ต้นทุน:** 5 bps ต่อหุ้นต่อขา (ไม่มี market impact แยก, ไม่มีค่ายืมหุ้นแยก) · ผลตอบแทน excess return หัก risk-free rate ใน Table 11 & 13 (WP p. 22–23, 26)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-001]] และ [[statarb-research]] โดยตรงในสามมุม:
  1. **หลักฐานต่อข้อโต้แย้ง `OLS β vs 1:1`:** บน S&P 500 ที่สะอาดจาก survivorship bias (1990–2015) ทั้ง Distance 1:1 (GGR) และ OLS β (CI1, CI2) ล้มเหลวพอกันหลังต้นทุน (Sharpe −0.55, −0.24, −0.37) — ยืนยันว่าแค่เปลี่ยนจาก 1:1 เป็น OLS β คงที่อาจไม่พอในตลาดหุ้นใหญ่ยุคหลัง
  2. **มุมมองใหม่เรื่อง state-space / Kalman filter:** PCI แสดงให้เห็นว่าบทบาทของ Kalman filter ไม่จำเป็นต้องเป็นการปรับ `β_t` ให้แกว่งตามเวลา (ซึ่งเสี่ยง overfit และ phantom P&L ตาม [[shcherbyna-2026-phantom-mean-reversion]]) แต่สามารถใช้ **คง `β` แล้วแยก random walk `R_t` ออกจาก transient spread `M_t`** ได้
  3. **คำเตือนยุคหลัง 2010:** แม้ PCI จะทำ 12.34%/ปี ตลอด 26 ปี แต่ช่วง 2010–2015 กลับติดลบ −2.76%/ปี (Sharpe −0.57) จึงเป็นเหตุผลชัดเจนว่า [[H-001]] ต้องทดสอบบนข้อมูลหลังปี 2010 ด้วย lag 1 วันและไม่ตัดสินจากผลรวมยุคเก่า
- สังเกตเรื่องการจัดคู่ (WP p. 15): CI1/CI2/PCI เลือกคู่ที่ดีที่สุด 1 คู่ต่อหุ้นแล้วคัด 20 คู่แรก ซึ่งเป็นรูปแบบลดความกระจุกตัวคล้ายที่ [[qureshi-2024-graphical-matching]] เสนอ แต่ยังยอมให้หุ้นตัวหนึ่งถูกเลือกเป็น partner ของหลายหุ้นได้

## Open questions
- ฉบับตีพิมพ์ใน *Quantitative Finance* 18(1), 121–138 (2018) มีการเพิ่ม lag 1 วันในการส่งคำสั่ง หรือขยายข้อมูลหลัง ต.ค. 2015 หรือไม่
- ถ้านำ PCI มาทดสอบบนชุดคู่เดียวกันกับ GGR (ไม่คัดด้วย in-sample Sharpe) และบังคับ lag 1 วัน ผลช่วง 1990–2009 จะลดลงมากน้อยแค่ไหน
- เหตุใด PCI จึงแพ้ GGR ในช่วง 2010–2015 (−2.76% เทียบ −0.18%) — เกิดจากการเทรดถี่กว่า 4 เท่า (6.48 เทียบ 1.41 ครั้ง/คู่) หรือเกิดจาก formation 48 เดือนปรับตัวไม่ทันโครงสร้างตลาด

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]] · [[look-ahead-bias]]
- บทความ: [[clegg-2018-partial-cointegration-explained]]
- hypothesis: [[H-001]]
