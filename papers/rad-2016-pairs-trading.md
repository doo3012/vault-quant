---
type: paper
citekey: rad-2016-pairs-trading
title: "The profitability of pairs trading strategies: distance, cointegration and copula methods"
authors: ["Hossein Rad", "Rand Kwong Yew Low", "Robert Faff"]
year: 2016
journal: "Quantitative Finance"
volume: 16
issue: 10
pages: "1541-1558"
doi: "10.1080/14697688.2016.1164337"
url: "https://doi.org/10.1080/14697688.2016.1164337"
working_paper: "Working paper (PDF created 2016-02-15 · SSRN 10.2139/ssrn.2614233)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เทียบ pairs trading 3 วิธี (distance 1:1, cointegration β จาก OLS, copula) บน CRSP หุ้นสหรัฐ 1962–2014 พร้อมต้นทุนแปรตามเวลา · หลังต้นทุน distance (38 bps/เดือน, monthly Sharpe 0.350) กับ cointegration (33 bps/เดือน, 0.350) สูสีมากและ copula อ่อนกว่า (5 bps) · แต่ cointegration ใช้สองขั้นเลือกคู่ต่างจาก distance จึงแยกผลของ β ออกจากการคัดคู่ได้ไม่ขาด"
model: "Gemini 4 Neon"
tags: [paper, statistical-arbitrage, pairs-trading, cointegration]
created: 2026-12-02
---

# The profitability of pairs trading strategies: distance, cointegration and copula methods

> อ่านจากฉบับ working paper (`raw/pdf/rad-2016-pairs-trading-wp.pdf` · 35 หน้า · สร้าง 2016-02-15 · sha256 `c50902c786ef`) ที่ผู้ใช้ดาวน์โหลดจาก SSRN (`10.2139/ssrn.2614233`)
> · **basis: working paper** ฉบับตีพิมพ์คือ *Quantitative Finance* 16(10), 1541–1558 (2016) ซึ่งยังไม่ได้อ่าน ตัวเลขและรายละเอียดอาจต่างจากฉบับตีพิมพ์

## สรุป 3 บรรทัด
- ทดสอบ pairs trading สามวิธี (Distance 1:1 · Cointegration แบบ Engle–Granger OLS β · Copula) บนหุ้นสหรัฐทั้งตลาดใน CRSP ช่วง ก.ค. 1962 – ธ.ค. 2014 (630 เดือน, 23,616 หุ้น) พร้อมต้นทุนแปรตามเวลา (p. 1, 8, 15)
- หลังหักต้นทุน (Return on Employed Capital) Distance ได้ผลตอบแทนส่วนเกินเฉลี่ย **38 bps/เดือน** (t = 5.39, monthly Sharpe 0.3498) สูสีมากกับ Cointegration ที่ **33 bps/เดือน** (t = 5.14, monthly Sharpe 0.3497) ขณะที่ Copula เหลือเพียง **5 bps/เดือน** (t = 1.58 ไม่ significant) (p. 1, 17 Table 3)
- ทุกวิธีมี Sharpe ลดลงตั้งแต่ราวปี 1985 และช่วงตลาดวิกฤต (11 ปีที่ S&P 500 แย่ที่สุด) Cointegration ทำ Sortino ratio ดีกว่า Distance (0.84 เทียบ 0.64) แต่ paper ไม่ได้ทดสอบนัยสำคัญของส่วนต่างระหว่าง Distance กับ Cointegration และคัดชุดคู่ต่างกันจึงแยกผลของ β ออกจากการคัดคู่ได้ไม่สมบูรณ์ (p. 18, 21, 27)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ข้อมูลคือหุ้นสามัญสหรัฐ (CRSP share codes 10–11) ก.ค. 1962 – ธ.ค. 2014 (13,216 วัน / 630 เดือน / 23,616 หุ้น) ตัด bottom decile market cap, หุ้นราคาต่ำกว่า $1 และหุ้นที่มีวันไม่ซื้อขาย | fact | p. 8 |
| 2 | ทุกวิธีใช้ formation 12 เดือน เทรด 6 เดือน ซ้อนกัน 6 พอร์ตต่อเดือน · Distance เลือก 20 คู่ที่ SSD ของราคาปรับฐานต่ำสุด แล้วเปิด $1/$1 เมื่อ spread เบี่ยงเกิน ±2 SD ของช่วง formation และปิดที่ 0 | fact | p. 8–9, 16 |
| 3 | Cointegration ใช้สองขั้น: เรียงตาม SSD ก่อนแล้วทดสอบ Engle–Granger OLS สองขั้นจนได้ 20 คู่ที่ cointegrated · spread = X_2 − βX_1 ปรับมาตรฐานด้วย μ_e, σ_e ของ formation · ถ้าต่ำกว่า −2 ซื้อ $1 หุ้น 2 ขาย β$ หุ้น 1 · ถ้าเกิน +2 ขาย 1/β$ หุ้น 2 ซื้อ $1 หุ้น 1 แต่หารผลตอบแทนด้วยฐานทุนเฉลี่ย $1 | fact | p. 10–11, 16 |
| 4 | Copula ใช้ 20 คู่ที่ SSD ต่ำสุด ฟิต marginal (Logistic 86.14%, Normal 11.10%) และ copula (Student-t 61.64%) ด้วย IFM + AIC/BIC · เปิดเมื่อดัชนี mispricing สะสมเกิน ±0.5 พร้อมกันสองฝั่ง ปิดเมื่อกลับเป็น 0 | fact | p. 13–14 Table 1 |
| 5 | ต้นทุนแปรตามเวลา (ตาม Do & Faff 2012): ค่าคอมฯ สถาบันลดจาก 70 bps (1962) เหลือ 9 bps (ยุคหลัง) + market impact 30 bps (1962–1988) และ 20 bps (1989 เป็นต้นไป) คูณสองสำหรับสองขา · ไม่รวมค่ายืมหุ้นขา short แยก | fact | p. 15 |
| 6 | ผลหลัก (Return on Employed Capital, 1962–2014): ก่อนต้นทุน Distance 91 bps/เดือน (Sharpe 0.7517), Cointegration 85 bps (0.7703), Copula 43 bps (0.6032) · หลังต้นทุน Distance 38 bps (t = 5.39, Sharpe 0.3498), Cointegration 33 bps (t = 5.14, 0.3497), Copula 5 bps (t = 1.58, 0.0749) | fact | p. 1, 17 Table 3 |
| 7 | ผลแบบ Return on Committed Capital (หาร 20 คู่ตลอด) หลังต้นทุน: Distance 32 bps/เดือน (Sharpe 0.3566), Cointegration 30 bps (0.3483), Copula 5 bps (t = 2.15, 0.1008) | fact | p. 16–17 Table 3 |
| 8 | Downside risk หลังต้นทุน: Cointegration ชนะด้าน Sortino (0.68 เทียบ 0.64), Kappa 3 (0.41 เทียบ 0.34) และเป็นวิธีเดียวที่ skewness เป็นบวก (+0.36 เทียบ −0.35) · แต่ Distance ชนะด้าน Max Drawdown (10.52% เทียบ 17.18%) และ Calmar (0.0366 เทียบ 0.0201) | fact | p. 17 Table 3, p. 19 Table 4 |
| 9 | อัตราการบรรจบ (convergence): Distance 62.53% (เฉลี่ย 21.15 วัน), Cointegration 61.35% (22.65 วัน), Copula 39.98% (26.30 วัน) · เทรดที่บรรจบของ Cointegration ได้เฉลี่ยสูงสุด 4.37% แต่เทรดที่ไม่บรรจบขาดทุนเฉลี่ยแรงสุด −4.36% (Distance −3.99%, Copula −2.15%) | fact | p. 20–21 Table 5 |
| 10 | Factor regression หลังต้นทุน (FF5 + Momentum + Liquidity): alpha ของ Distance 43 bps/เดือน (t = 7.09) และ Cointegration 38 bps (t = 6.45) significant ที่ 1% ส่วน Copula 5 bps (t = 1.62) ไม่ significant · Distance กับ Cointegration ไม่มีค่า beta ตลาด significant แต่สัมพันธ์ลบกับ Momentum และ Liquidity | fact | p. 23–24 Table 6 |
| 11 | ช่วงตลาดวิกฤต (11 ปีที่ S&P 500 แย่สุดจาก 53 ปี) Cointegration ชนะทุกวิธี โดย Sortino เพิ่มจาก 0.63 (ช่วงปกติ) เป็น 0.84 (ช่วงวิกฤต) ขณะที่ Distance ลดจาก 0.69 เหลือ 0.64 | fact | p. 26–27 Figure 7 |
| 12 | 5-year rolling Sharpe ของทั้งสามวิธีลดลงตั้งแต่ราวปี 1985 · และจำนวนเทรดเฉลี่ยจากช่วง 2007–2011 ไป 2012–2014 ลดลง 40% (Distance), 35% (Cointegration) และ 15% (Copula) | fact | p. 18 Figure 2, p. 28 |
| 13 | ผู้เขียนตีความว่าความอ่อนแอของ Copula มาจากสัดส่วนเทรดที่ไม่บรรจบสูง (60%) และเสนอว่าการลดเกณฑ์เปิดเทรดในยุคหลังอาจช่วยแก้ปัญหาจำนวนเทรดที่ลดลงได้เพราะต้นทุนถูกลงแล้ว | interpretation (ของผู้เขียน) | p. 20–21, 28, 30 |
| 14 | สำหรับ [[H-001]]: ผลที่ Distance กับ Cointegration สูสีกันยังไม่ตอบคำถาม "β ดีกว่า 1:1 หรือไม่" แบบสะอาด เพราะ (ก) สองวิธีเทรดชุดคู่ไม่เหมือนกัน (4,061 เทียบ 4,421 คู่) (ข) Cointegration ใช้ β คงที่ 6 เดือนจาก OLS ไม่ได้อัปเดตตามเวลา (ค) ไม่ได้ทดสอบนัยสำคัญของส่วนต่างระหว่างสองวิธี และ (ง) หารผลตอบแทนของขาที่ขนาดไม่เท่ากันด้วยฐาน $1 เหมือนกัน | interpretation (ของเรา) | p. 11, 16–17, 21 Table 5 |
| 15 | จุดที่ต้องตรวจเพิ่มเรื่องความถูกต้องในต้นฉบับ WP: (ก) เนื้อความ p. 24 ระบุว่าไม่มีปัจจัยใดรวมตลาดสัมพันธ์กับผลตอบแทนของ Copula แต่ Table 6 Panel A/C/E (p. 23) แสดง MKT ของ Copula significant ที่ 5% (t = 2.23–2.32) (ข) ตัวเลข Sum of D.P.P.M. ใน Table 5 (p. 21: 15,087 / 17,348 / 13,463) ต่างเล็กน้อยจากเนื้อความ p. 22 (15,026 / 17,307 / 13,450) (ค) เนื้อความไม่ระบุชัดว่าเลื่อนการเทรดหนึ่งวันหลังสัญญาณหรือไม่ | interpretation (ของเรา) | p. 9, 21–24 |

เลขหน้า: WP p. = pdf page (หน้า 1 เป็นหน้าปกไม่มีเลขพิมพ์ หน้า 2–35 พิมพ์เลขตรงกับลำดับ pdf page)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** CRSP daily US stocks (share codes 10, 11) ก.ค. 1962 – ธ.ค. 2014 · 630 เดือน · 23,616 หุ้น (p. 8)
- **universe:** ตัด bottom decile market cap ในช่วง formation, ตัดราคา < $1, ตัดหุ้นที่มีวันไม่ซื้อขาย (p. 8)
- **ช่วงเวลาและโครงสร้างพอร์ต:** formation 12 เดือน / trading 6 เดือน เริ่มพอร์ตใหม่ทุกเดือนได้ 6 overlapping portfolios เฉลี่ยน้ำหนักเท่ากัน (p. 8, 16) · ไม่มีการแบ่ง in-sample / out-of-sample แยกจากช่วงทดสอบ 1962–2014 แต่ใช้พารามิเตอร์ที่กำหนดคงที่ตามงานก่อนหน้า (Gatev et al. 2006 · Xie et al. 2014 อ้างผ่าน paper นี้)
- **การเลือกคู่และ hedge ratio:**
  - Distance: 20 คู่ SSD ต่ำสุด · 1:1 ($1 long / $1 short) · เปิด ±2 SD ของ formation ปิดที่ 0 (p. 9, 16)
  - Cointegration: คัดตาม SSD แล้วทดสอบ Engle–Granger OLS สองขั้นจนครบ 20 คู่ · spread `X2 − βX1` คงที่ตลอด 6 เดือน · เปิด ±2 SD ด้วยน้ำหนัก `$1 : β$` หรือ `$1 : 1/β$` ปิดที่ 0 (p. 10–11, 16)
  - Copula: 20 คู่ SSD ต่ำสุด · ฟิต marginal + copula (AIC/BIC) · เปิดที่ cumulative mispricing `±0.5` ปิดที่ 0 (p. 13–14)
- **ต้นทุน:** ค่าคอมฯ ลดตามเวลา 70 → 9 bps + market impact 30 bps (1962–1988) / 20 bps (1989+) คูณสองต่อคู่ · ไม่รวมค่ายืมหุ้น (p. 15)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-001]] ในโปรเจกต์ [[statarb-research]] โดยตรง: เป็นหลักฐานเชิงประจักษ์ระยะยาวชิ้นแรกใน vault ที่เทียบ spread `1:1` (Distance) กับ spread `Y − βX` (Engle–Granger OLS) หลังต้นทุนบนหุ้นสหรัฐทั้งตลาด
- ต่างจากงานของเราและบทเรียนสำหรับ [[H-001]]:
  - **แยกตัวแปรไม่ขาด:** paper เปลี่ยนทั้งวิธีคัดคู่ (เพิ่มด่าน Engle–Granger) และวิธีถ่วงน้ำหนัก (`β` แทน `1:1`) พร้อมกัน · [[H-001]] ต้องใช้ **ชุดคู่เดียวกัน** ทั้งฝั่ง `β` และฝั่ง `1:1` เพื่อวัดผลของ hedge ratio ล้วนๆ
  - **ฐานเงินทุน (capital normalization):** การเปิด `$1 : β$` แล้วหารด้วย `$1` ทำให้ leverage จริงของสองขาเปลี่ยนตาม `β` · [[H-001]] ควรปรับขนาดให้ gross exposure (`|w_Y| + |w_X|`) เท่ากันทั้งฝั่ง `β` และ `1:1`
  - **β คงที่ 6 เดือน:** paper ประมาณ β ครั้งเดียวใน formation 12 เดือน ไม่ใช่ rolling หรือ Kalman filter จึงยังไม่ตอบเรื่อง dynamic hedge ratio
  - **แนวโน้มยุคหลัง:** ผลตอบแทนและจำนวนเทรดลดลงชัดเจนหลังปี 1985 และหลัง 2009 · [[H-001]] ต้องรายงานผลหลังปี 2010 และรายงานตัววัดช่วงตลาดผันผวน/วิกฤตด้วย

## Open questions
- ฉบับตีพิมพ์ใน *Quantitative Finance* 16(10), 1541–1558 (2016) มีการแก้ตัวเลขใน Table 3/5/6 หรือเพิ่มการเลื่อนเวลาเทรด 1 วัน (one-day waiting rule) หรือไม่
- ถ้านำชุดคู่ 20 คู่เดียวกันของ Distance มาใช้ `β` จาก OLS เทียบกับ `1:1` โดยไม่เปลี่ยนชุดคู่ และปรับ gross exposure ให้เท่ากัน ผลจะเปลี่ยนจากที่ Distance ชนะเล็กน้อยหรือไม่
- เหตุใด Max Drawdown หลังต้นทุนของ Cointegration (17.18%) สูงกว่า Distance (10.52%) ทั้งที่ก่อนต้นทุนต่ำกว่า (4.59% เทียบ 7.37%) — มาจากขนาดขาที่เกิน `$1` เมื่อ `β` หรือ `1/β` สูงหรือไม่

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[pair-selection]]
- บทความ: [[rad-2016-pairs-trading-explained]]
- hypothesis: [[H-001]]
