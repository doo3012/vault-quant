---
type: paper
citekey: jin-2023-correlation-clustering
title: "Correlation Matrix Clustering for Statistical Arbitrage Portfolios"
authors: ["Qi Jin", "Mihai Cucuringu", "Álvaro Cartea"]
year: 2023
journal: "Proceedings of the Fourth ACM International Conference on AI in Finance (ICAIF '23)"
pages: "557-564"
doi: "10.1145/3604237.3626894"
url: "https://doi.org/10.1145/3604237.3626894"
working_paper: "Working paper ลงวันที่ 4 Sep 2023 · Oxford ORA PDF 21 หน้า · SSRN 10.2139/ssrn.4560455 · ฉบับ WP เรียงชื่อผู้เขียน Cartea, Cucuringu, Jin"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "แบ่งหุ้นเป็นกลุ่มด้วย signed spectral clustering (SPONGE, Laplacian) บน correlation ของ residual return แล้วเทรดสวนทางในแต่ละกลุ่ม (long ตัวที่แย่กว่าค่าเฉลี่ยกลุ่ม short ตัวที่ดีกว่า) · CRSP 2000–2022 ราว 600 หุ้น: ผลตอบแทนต่อปี 10–12% Sharpe 0.85–1.11 แต่กลุ่มตาม industry FF12 ได้ Sharpe 1.08 ใกล้กัน · ไม่หักต้นทุนเลยทั้งที่ rebalance ทุก 3 วัน ไม่มี out-of-sample"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, clustering, graph]
created: 2026-12-01
---

# Correlation Matrix Clustering for Statistical Arbitrage Portfolios

> อ่านจาก working paper ลงวันที่ 4 Sep 2023 (`raw/pdf/jin-2023-correlation-clustering.pdf` 21 หน้า จาก Oxford ORA) ที่ session `find-paper` ดาวน์โหลดไว้
> · **basis: working paper** ฉบับตีพิมพ์คือ ICAIF '23 หน้า 557–564 ซึ่งเราไม่ได้อ่าน (ACM คืน 403) ตัวเลข วิธี และเลขหน้าอาจต่างจากฉบับตีพิมพ์
> · ค่า correlation ระหว่างกลยุทธ์ (Figure 4) และจำนวนกลุ่มตามเวลา (Figure 2) อ่านจากภาพที่เรนเดอร์จาก PDF · ตัวเลขผลอื่นคัดจาก Table 1–2

## สรุป 3 บรรทัด
- กรอบสองขั้น: (1) หัก market beta (SPY) ออกจากผลตอบแทน แล้วแบ่งหุ้นเป็นกลุ่มด้วย clustering บน correlation matrix ที่มีทั้งค่าบวกและลบ (2) ในแต่ละกลุ่ม long หุ้นที่ผลตอบแทนต่ำกว่าค่าเฉลี่ยกลุ่ม short ตัวที่สูงกว่า (p. 1–2, 7–9)
- CRSP ม.ค. 2000–ธ.ค. 2022 ราว 600 หุ้นต่อวัน: ทุกวิธีได้ผลตอบแทนต่อปีเกิน 10% ดีสุดคือ SPONGEsym 12.05% Sharpe 1.11 Sortino 2.01 เทียบ SPY 6.59% Sharpe 0.32 (p. 12–14 Table 1)
- แต่พอร์ตแบบเดียวกันที่จัดกลุ่มตาม industry Fama–French 12 ได้ 10.13% Sharpe 1.08 (p. 13 Table 1) และ paper ไม่หักต้นทุนการซื้อขายเลย ทั้งที่จัดพอร์ตใหม่ทุก 3 วัน (p. 13)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | Table 1 คอลัมน์ MP (ผลตอบแทนต่อปี % / Sharpe / Sortino): SPONGE 10.99 / 1.02 / 1.81 · SPONGEsym 12.05 / 1.11 / 2.01 · Spectral 10.96 / 1.03 / 1.82 · Lap_sym 11.19 / 0.91 / 1.60 · Lap_rw 10.38 / 0.85 / 1.47 | fact | p. 13 Table 1 |
| 2 | benchmark: พอร์ตแบบเดียวกันที่จัดกลุ่มตาม Fama–French 12 industry ได้ 10.13 / 1.08 / 1.90 · SPY ได้ 6.59 / 0.32 / 0.50 (รายงานในคอลัมน์ Fixed K) | fact | p. 11, 13 Table 1 |
| 3 | ขั้นเตรียมข้อมูล: residual return = ผลตอบแทนหุ้น − β × ผลตอบแทน SPY โดย β จาก rolling window 60 วัน · correlation matrix ของ residual return ถูกมองเป็น signed weighted network | fact | p. 1, 7–8 |
| 4 | clustering 5 แบบ: SPONGE และ SPONGEsym (generalized eigenproblem ของ Laplacian ฝั่งบวกและลบ) · Spectral บนค่าสัมบูรณ์ของ correlation · Signed Laplacian แบบ random-walk และ symmetric · ทุกแบบหา eigenvector K ตัวแล้วใช้ k-means++ | fact | p. 3–6 |
| 5 | จำนวนกลุ่ม K เลือกใหม่ทุกครั้งที่จัดพอร์ตจากข้อมูล 20 วัน: นับ eigenvalue ที่เกินขอบบน λ+ ของ Marchenko–Pastur หรือจำนวน eigenvalue ที่อธิบาย variance 90% · เทียบกับ K คงที่ 30 · วิธีแบบปรับได้เลือก 10–20 กลุ่มในวันส่วนใหญ่ | fact | p. 10–11 |
| 6 | สัญญาณ: ในแต่ละกลุ่ม หุ้นที่ผลรวมผลตอบแทนดิบเกินค่าเฉลี่ยกลุ่มมากกว่า p ในช่วง w วันคือ "previous winner" (short) ต่ำกว่า −p คือ "previous loser" (long) · น้ำหนักเท่ากันในแต่ละฝั่ง เงินฝั่ง long และ short รวมกันเป็นหนึ่งต่อกลุ่ม · จัดพอร์ตใหม่ทุก ℓ วัน หรือเร็วกว่าถ้ากำไรถึง q (stop-win) | fact | p. 8–9 |
| 7 | ค่าที่ใช้: w = 5 วัน (ทั้ง correlation matrix และค่าเฉลี่ยกลุ่ม) · ℓ = 3 วัน · p = 0 · q = 5% · ใช้ 20 วันเลือก K และ 60 วันประมาณ β | fact | p. 13 |
| 8 | ข้อมูล: CRSP daily ม.ค. 2000–ธ.ค. 2022 หุ้น NYSE, Amex, NASDAQ · แต่ละวันเลือกเฉพาะหุ้นที่ market cap อยู่ใน 25% บนสุด (ราคาปิด × จำนวนหุ้น) ได้ราว 600 หุ้นต่อวัน · ราคาปิดปรับ split และปันผล | fact | p. 12 |
| 9 | ผู้เขียนทดสอบนัยสำคัญของ Sharpe ตาม Bailey และ López de Prado (2014 อ้างผ่าน paper นี้) และรายงานว่าทุกกลยุทธ์มีนัยสำคัญทางสถิติที่ระดับ 0.01% ส่วน SPY ไม่มีนัยสำคัญที่ 10% · ไม่รายงานจำนวน trial ที่ใช้ในการทดสอบ | fact | p. 15 |
| 10 | correlation ของผลตอบแทนรายวัน (Figure 4, K จาก MP): ทุกกลยุทธ์กับ SPY ราว 0.00 · clustering กับ FF12 0.72–0.75 · clustering ด้วยกันเอง 0.91–0.97 | fact | p. 16 Figure 4 |
| 11 | ความเหมือนของกลุ่มกับ FF12 ช่วง 2019–2022 วัดด้วย Adjusted Rand Index 13.2–15.2% (Table 2) · SPONGE 12 กลุ่มบน 377 หุ้นที่เทรดทุกวันซ้อนกับ Utilities, Energy, Business Equipment, Healthcare และมีกลุ่มใหญ่หนึ่งกลุ่มที่ผสมทุก sector ยกเว้น Utilities กับ Energy | fact | p. 16–17 Figure 5, Table 2 |
| 12 | ผู้เขียนตีความว่า: ผลไม่ไวต่อจำนวนกลุ่มและวิธี clustering · ผลอธิบายด้วย mean reversion ภายใน industry ได้ไม่หมด · จำนวนกลุ่มที่ลดลงช่วงวิกฤต (2008, ส.ค. 2011, 2020) แสดงว่าวิธีปรับ K จับการเปลี่ยนของตลาดได้ · ผลลัพธ์ "มีนัยทางเศรษฐกิจ" | interpretation (ของผู้เขียน) | p. 1, 14–15, 17–18 |
| 13 | paper ไม่หักต้นทุนการซื้อขายเลย ("zero-cost" ในเนื้อความหมายถึงพอร์ตที่ long กับ short หักล้างกัน p. 6, 9) ทั้งที่จัดพอร์ตใหม่ทุก 3 วันกับหุ้นราว 600 ตัว · ไม่มีช่วง out-of-sample และไม่อธิบายว่าเลือก w, ℓ, q อย่างไร · ผลตอบแทน 10–12% ต่อปีจึงเป็นผลก่อนต้นทุนที่อาจหายไปมากเมื่อหักต้นทุน | interpretation (ของเรา) | p. 6, 9, 12–13 |
| 14 | FF12 ได้ Sharpe 1.08 สูงกว่า clustering ทุกวิธีในทุกคอลัมน์ ยกเว้น SPONGEsym ในคอลัมน์ MP (1.11) และ 90% Eigen (1.10) ส่วน SPONGEsym แบบ K คงที่ได้ 1.03 · ข้อได้เปรียบของ clustering เหนือ industry จึงเล็ก ส่วน correlation 0.72–0.75 กับ FF12 บอกว่าผลส่วนใหญ่ซ้อนกับ mean reversion ภายใน industry | interpretation (ของเรา) | p. 13 Table 1, p. 16 Figure 4 |
| 15 | เส้น MP ใน Figure 2 อยู่ที่ 19 กลุ่มเกือบตลอด ซึ่งเท่ากับ 20 วันลบหนึ่ง คือจำนวน eigenvalue ที่ไม่เป็นศูนย์สูงสุดของ correlation matrix จากข้อมูล 20 วัน · จำนวนกลุ่มแบบ MP จึงน่าจะสะท้อนความยาว window มากกว่าโครงสร้างตลาด · และ clustering ใช้ correlation จากข้อมูลแค่ 5 วันกับหุ้นราว 600 ตัว ทำให้กลุ่มน่าจะมี noise สูง | interpretation (ของเรา) | p. 11, 13–14 Figure 2 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของ WP = pdf page − 1 (หน้าปกไม่มีเลข)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** CRSP daily returns ผ่าน WRDS · ราคาปิดปรับ split และปันผล · industry จาก SIC code แปลงเป็น Fama–French 12 (p. 12)
- **universe:** หุ้น NYSE, Amex, NASDAQ ที่ market cap อยู่ใน 25% บนสุดของแต่ละวัน ราว 600 ตัว (p. 12) · ไม่ระบุการจัดการหุ้นที่ถูกถอดจากตลาด
- **ช่วงเวลา:** ม.ค. 2000–ธ.ค. 2022 ช่วงเดียว ไม่แบ่ง in-sample / out-of-sample (p. 12)
- **การจัดกลุ่ม:** residual return จาก β กับ SPY (60 วัน) → correlation matrix 5 วัน → clustering 5 แบบ · K จาก MP หรือ 90% variance บนข้อมูล 20 วัน หรือ K = 30 (p. 7–11, 13)
- **สัญญาณ:** ผลรวมส่วนต่างของผลตอบแทนดิบจากค่าเฉลี่ยกลุ่มในช่วง 5 วัน · p = 0 คือทุกหุ้นในกลุ่มอยู่ฝั่งใดฝั่งหนึ่ง (p. 9, 13)
- **พอร์ต:** contrarian ภายในกลุ่ม น้ำหนักเท่ากันในแต่ละฝั่ง long + short = 1 ต่อกลุ่ม · ถือ 3 วัน หรือออกก่อนเมื่อกำไร 5% (p. 9, 13)
- **ต้นทุน:** ไม่มี (ดู claim 13) · Sharpe คิด risk-free = 0 (p. 11)
- **ผลตอบแทนสะสม (Figure 3):** รวมผลตอบแทนรายวันแบบไม่ทบต้น (p. 15)

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-005]] โดยตรง: H-005 มีตัวเลือกให้คะแนนคู่จาก "community ร่วม" ใน graph 13F ส่วน paper นี้แบ่งกลุ่มหุ้นจาก graph correlation ของราคาแล้วเทรดในกลุ่ม · ผลที่น่าสนใจสำหรับเราคือ industry FF12 ได้ผลใกล้กับ clustering มาก (claim 14) แปลว่าวิธีแบ่งกลุ่มแบบใหม่ต้องชนะ baseline แบบ industry ให้ได้ก่อน ซึ่งตรงกับตัวเลือก "คู่ใน industry เดียวกัน" ในโปรโตคอล v1 ข้อ 8 ของ [[statarb-research]] (interpretation เรา)
- ต่างจากงานของเรา:
  - **ข้อมูลที่ใช้จัดกลุ่ม:** paper ใช้ correlation ของราคา 5 วัน ซึ่งเป็นข้อมูลชุดเดียวกับที่ใช้เทรด · งานของเราใช้ 13F หรือข้อความ ซึ่งแยกจากราคา
  - **หน่วยการเทรด:** paper เทรดหุ้นรายตัวเทียบค่าเฉลี่ยกลุ่ม ไม่ใช่คู่ · ใกล้กับแนว triangulation ที่รวมหลายคู่เป็นคะแนนรายหุ้น ([[popquants-statistical-arbitrage-workshop-2026]] p. 33–35) มากกว่า pairs ใน [[H-002]]–[[H-005]]
  - **อัลกอริทึม:** signed spectral clustering + k-means++ ต้องกำหนด K ล่วงหน้า ต่างจาก Leiden ที่ [[H-005]] วางไว้ ซึ่งหาจำนวนกลุ่มเองจาก quality function ([[traag-2019-leiden]] p. 1–3)
  - **ต้นทุนและการทดสอบ:** paper ไม่มีทั้งต้นทุนและ out-of-sample ซึ่งโปรโตคอล v1 บังคับทั้งสองอย่าง
- กลุ่มที่ไม่ทับกัน (หุ้นหนึ่งตัวอยู่กลุ่มเดียว) ทำให้หุ้นไม่ถูกนับซ้ำข้ามกลุ่ม ซึ่งเป็นผลแบบเดียวกับที่ [[qureshi-2024-graphical-matching]] ได้จาก matching (p. 14) แต่ paper นี้ไม่ได้วัดเรื่องนี้ (interpretation เรา)

## Open questions
- ผลตอบแทนเหลือเท่าไรเมื่อหักต้นทุน ด้วย turnover ที่ต้องจัดพอร์ตใหม่ทุก 3 วัน (paper ไม่รายงาน turnover) · ตอบแล้วโดย [[korniejczuk-2024-graph-clustering]] (p. 7 Table 1): replicate บนข้อมูล Yahoo แล้วหักต้นทุน 0.05% ต่อครั้ง เหลือ 2.44% ต่อปี Sharpe 0.28
- universe ของวันใดใช้ market cap จากราคาปิดของวันเดียวกับที่ตัดสินใจหรือไม่ (p. 12 ไม่ระบุ) ถ้าใช่อาจมี [[look-ahead-bias]]
- การทดสอบ Sharpe ตาม Bailey และ López de Prado ต้องใช้จำนวน trial แต่ paper ไม่ได้บอกว่าใช้จำนวนเท่าไร (p. 15) ตัวเลขนัยสำคัญจึงตรวจซ้ำไม่ได้
- กลุ่มจาก correlation 5 วันเปลี่ยนบ่อยแค่ไหนระหว่างรอบ 3 วัน (paper ไม่รายงานความเสถียรของกลุ่ม)
- ฉบับตีพิมพ์ ICAIF '23 (8 หน้า) ตัดหรือเปลี่ยนผลส่วนไหนจาก WP 21 หน้านี้
- ถ้าใช้ 13F แทน correlation ของราคาเป็น graph สำหรับ clustering แบบเดียวกัน จะยังได้กลุ่มที่ทำ mean reversion ได้หรือไม่ (เป็นคำถามแบบเดียวกับ [[H-005]])

## เกี่ยวข้องกับ
- concept: [[community-detection]] · [[pair-selection]] · [[statistical-arbitrage]] · [[mean-reversion]]
- บทความ: [[jin-2023-correlation-clustering-explained]]
- hypothesis: [[H-005]]
