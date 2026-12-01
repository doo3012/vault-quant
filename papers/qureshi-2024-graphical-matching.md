---
type: paper
citekey: qureshi-2024-graphical-matching
title: "Pairs Trading Using a Novel Graphical Matching Approach"
authors: ["Khizar Qureshi", "Tauhid Zaman"]
year: 2024
journal: ""
doi: "10.48550/arXiv.2403.07998"
url: "https://arxiv.org/abs/2403.07998"
working_paper: "arXiv:2403.07998v1 (12 Mar 2024, stat.AP) · 32 หน้า · ผู้เขียนสังกัด MIT และ Yale School of Management"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เลือกคู่ด้วย maximum weight matching บน graph ที่น้ำหนักเส้นคือ −(ADF t-stat) ทำให้หุ้นแต่ละตัวอยู่ได้คู่เดียว · S&P 500 ม.ค. 2017–พ.ค. 2023: gross Sharpe 1.23 เทียบ baseline top-250 p-value 0.34/0.48 · net 1.12 เทียบ −0.49/−0.13 · ไม่มีการแบ่ง out-of-sample และตารางผลมีจุดที่ขัดกันเอง"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, pairs-trading, pair-selection, graph]
created: 2026-12-01
---

# Pairs Trading Using a Novel Graphical Matching Approach

> อ่านจาก arXiv v1 ลงวันที่ 12 Mar 2024 (`raw/pdf/qureshi-2024-graphical-matching-wp.pdf` 32 หน้า) ที่ session `find-paper` ดาวน์โหลดไว้
> · **basis: working paper** ยังไม่พบฉบับตีพิมพ์ในวารสาร ถ้ามีฉบับตีพิมพ์ภายหลัง ตัวเลขและวิธีอาจต่างจากนี้
> · ภาพ (Figure 1–5) ดูจากภาพที่เรนเดอร์จาก PDF · ตัวเลขผลคัดจาก Table 1–4 และตรวจกับเนื้อความรอบข้าง

## สรุป 3 บรรทัด
- ปัญหาที่ผู้เขียนชี้: ถ้าเลือก 250 คู่ที่ p-value ของการทดสอบ cointegration ต่ำสุด หุ้นไม่กี่ตัวจะซ้ำอยู่ในหลายคู่ (median 1,748 คู่ของคู่ที่ใช้หุ้นร่วมกันต่อเดือน เทียบกับ 249.5 ถ้าสุ่ม p. 11–12) ทำให้ covariance ระหว่างคู่สูงและ Sharpe ต่ำ
- วิธีแก้: สร้าง graph ที่ node คือหุ้น เส้นคือคู่ น้ำหนักคือค่าลบของ ADF t-statistic แล้วเลือกคู่ด้วย maximum weight matching ซึ่งบังคับให้หุ้นแต่ละตัวอยู่ได้คู่เดียว (p. 13–14)
- S&P 500 ม.ค. 2017–พ.ค. 2023: matching ได้ gross Sharpe 1.23 เทียบ baseline 0.34 (q-score) และ 0.48 (z-score) และ S&P 500 0.59 (p. 20 Table 2) · หลังต้นทุน matching ได้ 1.12 ส่วน baseline ติดลบ (p. 21 Table 3)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | gross: Sharpe MQ 1.23 · MZ 1.23 · BQ 0.34 · BZ 0.48 · S&P 500 0.59 · ผลตอบแทนสะสม MQ 73.65% · MZ 74.87% · BQ 17.96% · BZ 38.30% · S&P 500 88.25% · drawdown ทุกกลยุทธ์ไม่เกิน −8.48% เทียบ S&P 500 −19.49% (M/B = matching/baseline, Q/Z = q-score/z-score) | fact | p. 1, 19–20 Table 2 |
| 2 | net: Sharpe MQ 1.12 · MZ 1.12 · BQ −0.49 · BZ −0.13 · ผลตอบแทนสะสม MQ 64.73% · MZ 66.34% · BQ −26.15% · BZ −13.40% · ผลตอบแทนต่อปี MQ 7.64% · MZ 7.25% เทียบ S&P 500 10.79% | fact | p. 19, 21 Table 3 |
| 3 | ในแบบจำลองของผู้เขียน (log ราคาเป็น random walk ปกติ spread ของคู่ cointegrated เป็น i.i.d. ปกติ) สองคู่ cointegrated ที่ใช้หุ้นร่วมกันมี Cov = (e^{σ1²} − 1)·E[r_a]·E[r_b] ซึ่งเป็นบวกเพราะผลตอบแทนเฉลี่ยของคู่ cointegrated เป็นบวก (Theorem 1–2) | fact | p. 5–8, 27–30 |
| 4 | ในแบบจำลองเดียวกัน คู่ที่ไม่ cointegrated ให้ผลตอบแทนเฉลี่ยเป็นศูนย์แต่ยังมี variance และ covariance กับคู่อื่นที่ใช้หุ้นร่วมกัน (Theorem 3–4) | fact | p. 8–9, 30–32 |
| 5 | S&P 500 มีคู่ที่เป็นไปได้ราว 125,000 คู่ ถ้าไม่มีคู่ใด cointegrated เลย การใช้เกณฑ์ p < 0.01 โดยไม่แก้ multiple testing จะได้คู่ที่ไม่ cointegrated ผ่านเกณฑ์ราว 1,250 คู่ · matching เลือกได้มากสุด 250 คู่ | fact | p. 10 |
| 6 | พอร์ต baseline 250 คู่ (p-value ต่ำสุด ม.ค. 2021–ส.ค. 2023) มี median 1,748 คู่ของคู่ที่ใช้หุ้นร่วมกันต่อเดือน · random graph G(500, 0.002) คาดว่ามี 249.5 · ผู้เขียนบอกว่าต่างกันเกือบเจ็ดเท่า | fact | p. 11–12 |
| 7 | Sharpe ตามทฤษฎี (Table 1): baseline 0.50 · matching 1.18 โดยสมมติทั้งสองพอร์ตมีคู่ cointegrated n1 = 1 และไม่ cointegrated n2 = 249 · covariance ของคู่ที่ใช้หุ้นร่วมเป็น 50% ของ variance ของ baseline | fact | p. 10–13 Table 1 |
| 8 | วิธีเลือกคู่: regress log ราคาของหุ้นสองตัวบนข้อมูลย้อนหลัง (log p_j = μ + β log p_i + ε) → ADF แบบ lag เดียวบน residual → น้ำหนักเส้น = −t-statistic บน graph ที่เชื่อมทุกคู่ → maximum weight matching (Edmonds 1965 · Galil 1986 อ้างผ่าน paper นี้) ได้ไม่เกิน n/2 คู่ | fact | p. 12–14 |
| 9 | วิธีเทรด: ทุกวันคำนวณ regression ใหม่ด้วย window 2 ปี · z-score ของ residual ตัดที่ ±3 แล้วเทียบเกณฑ์ k (paper ไม่ได้บอกค่า k ที่ใช้ใน simulation) · ซื้อ i β ดอลลาร์ ขาย j 1 ดอลลาร์ · q-score = (ε − median) / IQR แล้วน้ำหนัก = ปัดค่าสัมบูรณ์ของ q เป็นจำนวนเต็ม | fact | p. 15–17 |
| 10 | การทดลอง: หุ้น S&P 500 ม.ค. 2017–พ.ค. 2023 ราคาปรับปันผลและ split จาก Yahoo · เลือกคู่ใหม่ทุกเดือนด้วยข้อมูล 2 ปี · baseline = 250 คู่ p-value ต่ำสุด · ต้นทุน 1% ต่อปีต่อหุ้น = 0.00397% ต่อวันที่มีการเทรด อ้างเอกสารของ SEC | fact | p. 18 |
| 11 | median turnover รายเดือนของ matching เป็นหนึ่งในสามของ baseline (Figure 3 q-score) · retention (Jaccard ของคู่ระหว่างเดือน) ของ matching ต่ำกว่าตลอด · concentration ของ baseline (จำนวนคู่สูงสุดที่หุ้นตัวเดียวอยู่) เฉลี่ย 10.2 และเกิน 100 ได้ ส่วน matching เท่ากับ 1 ตามโครงสร้าง | fact | p. 22–24 Figure 3–5 |
| 12 | correlation ของผลตอบแทน gross กับ S&P 500: MQ −0.27 · MZ −0.25 · BQ −0.17 · BZ −0.14 · มี.ค. 2020 S&P 500 −35% matching +15% · ปี 2022 S&P 500 −18% matching +10% | fact | p. 20–21 Table 4 |
| 13 | ผู้เขียนตีความว่า Sharpe จาก simulation ใกล้ค่าทางทฤษฎีจึงยืนยันความถูกต้องของกรอบทฤษฎี · pairs trading อาจเคลื่อนสวนตลาด · q-score ช่วยลดการขาดทุนหนักแลกกับผลตอบแทนที่ต่ำลงเล็กน้อย · และวิธีนี้ขยายไปเป็น hypergraph ของกลุ่มหุ้นได้ | interpretation (ของผู้เขียน) | p. 20, 25 |
| 14 | ตัวเลขในตารางขัดกันเองอย่างน้อยสามจุด: (ก) net ผลตอบแทนต่อปี MQ 7.64% > MZ 7.25% แต่ผลตอบแทนสะสม MQ 64.73% < MZ 66.34% (Table 3) ขณะที่ gross เรียงตรงกัน · (ข) net max single day ของ BQ 4.90% สูงกว่า gross 3.49% ทั้งที่ net = gross − ค่าธรรมเนียม (Table 2 vs 3) · (ค) caption Figure 2 บอกว่าภาพขวาคือ gross แต่ภาพซ้ายมีเส้นสูงกว่าซึ่งตรงกับตัวเลข gross | interpretation (ของเรา) | p. 19–21 |
| 15 | ผลน่าจะดีเกินจริงหรือเทียบกับงานอื่นไม่ได้: ไม่มีช่วง out-of-sample · ไม่บอกค่า k · การปัด q-score เลือกเพราะ "ให้ผลดีใน simulation" · ไม่บอกว่ารายชื่อ S&P 500 เป็นรายชื่อ ณ แต่ละวันหรือรายชื่อปัจจุบัน (survivorship) · ต้นทุน 1% ต่อปีไม่ได้คิดตาม turnover · และทฤษฎีสมมติให้สองพอร์ตมีคู่ cointegrated เท่ากัน ทั้งที่ matching อาจต้องเลือกคู่ที่อ่อนกว่า | interpretation (ของเรา) | p. 10, 15, 17–18 |

เลขหน้า: เลขที่พิมพ์มุมขวาบนของหน้า = pdf page (หน้า 1 ไม่มีหัวกระดาษแต่มีเลข 1 ท้ายบทคัดย่อ)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ราคาหุ้นรายวันปรับปันผลและ split จาก Yahoo Finance · รายชื่อ S&P 500 จาก S&P Global (อ้างอิงปี 2020 เข้าถึง 2023-04-30) (p. 18, 26–27) · ค่าพารามิเตอร์ของทฤษฎีประมาณจากข้อมูล 2010–2023 และ ม.ค. 2021–ส.ค. 2023 (p. 11)
- **universe:** หุ้นใน S&P 500 ไม่ระบุการกรองสภาพคล่องหรือการจัดการหุ้นที่เข้าออกดัชนี (p. 18)
- **ช่วงเวลา:** ม.ค. 2017–พ.ค. 2023 ช่วงเดียว ไม่มีการแบ่ง in-sample / out-of-sample (p. 18)
- **การเลือกคู่:** ทุกเดือน regress log ราคาคู่ละครั้งบน window 2 ปี · ADF lag เดียว · baseline = 250 คู่ p-value ต่ำสุด · matching = maximum weight matching บนน้ำหนัก −t (p. 13–14, 18)
- **สัญญาณ:** z-score ที่ winsorize ±3 กับเกณฑ์ k หรือ q-score ที่ใช้ median และ IQR · ปัดค่า q ให้เป็นน้ำหนัก (p. 15–17)
- **พอร์ต:** ลงทุนหนึ่งหน่วยต่อคู่ในทฤษฎี (p. 10) · ขาหนึ่ง β ดอลลาร์อีกขาหนึ่ง 1 ดอลลาร์ (p. 16)
- **ต้นทุน:** 1% ต่อปีต่อหุ้น หักเป็น 0.00397% ต่อวันที่คู่มีการเทรด ไม่มีค่ายืมหุ้นหรือ slippage แยก (p. 18)
- **โค้ด:** ผู้เขียนอ้าง GitHub `kai-trading-bot/pair` (p. 17, 26)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับขั้นเลือกคู่ของ "โปรโตคอลเลือกคู่ v1" ใน [[statarb-research]] ซึ่งใช้ร่วมกันโดย [[H-002]] ถึง [[H-005]] โดยตรง
  โปรโตคอลร่างให้จับคู่ด้วย mutual top-K ([[popquants-statistical-arbitrage-workshop-2026]] p. 89) ซึ่งไม่ได้ห้ามหุ้นตัวเดียวอยู่หลายคู่ และให้น้ำหนักเท่ากันทุกคู่ที่เปิด
  ถ้าหุ้นไม่กี่ตัวกระจุกอยู่ในหลายคู่แบบที่ paper พบ (p. 11–12, 24) ความเสี่ยงของพอร์ตจะขึ้นกับหุ้นตัวนั้น ไม่ว่าคะแนนคู่จะมาจาก ADF, embedding หรือ graph (interpretation เรา)
- matching ใช้กับคะแนนคู่แบบใดก็ได้ ไม่จำเป็นต้องเป็น ADF t-stat: ใส่ cosine similarity ของ embedding ([[H-002]], [[H-003]]) หรือคะแนนจาก graph ([[H-004]], [[H-005]]) เป็นน้ำหนักเส้นได้ (interpretation เรา · paper ทดสอบเฉพาะ t-stat p. 25)
- ต่างจากงานของเรา:
  - **คะแนนคู่:** paper ใช้ความสัมพันธ์ของราคาล้วน งานของเราใช้ข้อมูลการถือหุ้นหรือข้อความ แล้วค่อยเทรด spread ของราคา
  - **spread:** paper ใช้ β จาก regression ทุกกรณี โปรโตคอล v1 ร่างไว้เป็น 1:1 (ดู [[H-001]])
  - **ต้นทุน:** paper ใช้ 1% ต่อปีต่อหุ้น โปรโตคอล v1 ร่างไว้เป็น 5 bps × turnover ตัวเลข net ของ paper จึงเทียบกับของเราตรงๆ ไม่ได้
  - **การทดสอบ:** paper ไม่มี out-of-sample โปรโตคอล v1 บังคับให้มี
- triangulation ของ PopQuants รวม vote ของหุ้นที่อยู่หลายคู่เป็นสถานะสุทธิตัวเดียว ([[popquants-statistical-arbitrage-workshop-2026]] p. 33–35) ส่วน matching ห้ามไม่ให้หุ้นอยู่หลายคู่ตั้งแต่ต้น ทั้งสองเป็นคำตอบคนละแบบต่อปัญหาหุ้นซ้ำ (interpretation เรา)

## Open questions
- ค่า k ของ z-score ที่ใช้ใน simulation คือเท่าไร (p. 15 บอกแค่ว่า "เลือกค่าหนึ่ง") ต้องดูในโค้ดของผู้เขียน
- ตัวเลขที่ขัดกันใน Table 3 (claim 14) มาจากการพิมพ์ผิดหรือสลับคอลัมน์ ต้องรันโค้ดของผู้เขียนหรือรอฉบับแก้
- ต้นทุนหักต่อวันที่มีการเทรดเท่านั้น แต่ baseline เสียจาก gross ไป net มากกว่า matching หลายเท่า (Table 2 vs 3) วิธีคำนวณจริงผูกกับ turnover อย่างไร
- Figure 5 วาด concentration เป็นรายวันทั้งที่เลือกคู่รายเดือน (p. 24–25) วัดจากคู่ที่ถือสถานะอยู่จริงในแต่ละวันหรือไม่
- Figure 2 มีกระโดดขึ้นแรงช่วงมี.ค. 2020 ในทุกกลยุทธ์ (p. 19) ถ้าตัดช่วงนี้ออก ช่องว่าง Sharpe ระหว่าง matching กับ baseline ยังอยู่หรือไม่
- matching เลือกเกือบ n/2 คู่เสมอ รวมคู่ที่ cointegration อ่อน (ผู้เขียนเสนอการตัดคู่อ่อนเป็นงานต่อไป p. 25) ถ้าเพิ่มเกณฑ์ขั้นต่ำก่อน matching ผลเปลี่ยนอย่างไร
- maximum weight matching เปลี่ยนทั้งชุดได้เมื่อน้ำหนักเปลี่ยนเล็กน้อย retention ที่ต่ำ (p. 23) สะท้อนความไม่เสถียรของคู่หรือความหลากหลายตามที่ผู้เขียนตีความ

## เกี่ยวข้องกับ
- concept: [[pair-selection]] · [[cointegration]] · [[statistical-arbitrage]]
- บทความ: [[qureshi-2024-graphical-matching-explained]]
- project: [[statarb-research]] (โปรโตคอล v1 ข้อ 5 การจับคู่)
