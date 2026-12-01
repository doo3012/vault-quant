---
type: paper
citekey: saric-2024-preference-graph
title: "Statistical arbitrage portfolio construction based on preference relations"
authors: ["Fredi Šarić", "Stjepan Begušić", "Andro Merćep", "Zvonko Kostanjčar"]
year: 2024
journal: "Expert Systems with Applications"
volume: 238
pages: "121906"
doi: "10.1016/j.eswa.2023.121906"
url: "https://doi.org/10.1016/j.eswa.2023.121906"
working_paper: "arXiv:2310.08284v1 (12 Oct 2023, q-fin.PM) · ลงวันที่ 13 Oct 2023 · 23 หน้า · University of Zagreb"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "รวมสัญญาณ pairs trading ที่ขัดกันจากทุกคู่เป็นคะแนนรายหุ้นด้วย potential method (คะแนน = ค่าเฉลี่ย z-score ของคู่ที่หุ้นนั้นอยู่) บน preference graph แล้ว long/short หุ้น 20 ตัวบนและล่าง · หุ้นสหรัฐ 553 ตัว 1990–2019 ต้นทุน 0.1% เทรดราคาเปิดวันถัดไป: excess return 14.03% ต่อปี t = 3.94 · 50 หุ้นไม่ได้ผล · ไม่มี out-of-sample ไม่บอกแหล่งข้อมูล และทฤษฎีสมมติให้ noise ของคู่ไม่ correlate กัน"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, pairs-trading, graph]
created: 2026-12-01
---

# Statistical arbitrage portfolio construction based on preference relations

> อ่านจาก arXiv v1 ลงวันที่ 13 Oct 2023 (`raw/pdf/saric-2024-preference-graph-wp.pdf` 23 หน้า) ที่ session `find-paper` ดาวน์โหลดไว้
> · **basis: working paper** ฉบับตีพิมพ์คือ *Expert Systems with Applications* 238, 121906 (2024) ซึ่งเราไม่ได้อ่าน (closed access) ตัวเลข วิธี และเลขหน้าอาจต่างจากฉบับตีพิมพ์
> · ผลใน Figure 3–5 อ่านจากภาพ (boxplot) ตัวเลขที่อ้างตรงมาจาก Table 1–3 และเนื้อความ

## สรุป 3 บรรทัด
- ถ้าเทรดหลายคู่พร้อมกัน สัญญาณจะขัดกันเอง เช่นคู่หนึ่งบอกให้ long หุ้น A อีกคู่บอกให้ short หุ้น A ผู้เขียนแปลงสัญญาณทุกคู่เป็น preference graph แล้วใช้ potential method หาคะแนนรายหุ้นที่สอดคล้องกันที่สุด (p. 1, 4–5)
- สัญญาณของคู่คือ z-score ของ log(ราคา A / ราคา B) เทียบค่าเฉลี่ย 60 วัน · ตัดคู่ที่ |z| < 3 · เลือกหุ้น 20 ตัวบนและล่าง · rebalance ทุกวัน ต้นทุน 0.1% เทรดที่ราคาเปิดวันถัดไป (p. 6–9 Table 1)
- หุ้นสหรัฐ 553 ตัว 1990–2019: excess return 14.03% ต่อปี SD 18.95% t = 3.94 · สุ่ม 250 ตัวได้ median 8.95% · สุ่ม 50 ตัวได้ −0.54% (p. 10 Table 2)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ปัญหา: เมื่อใช้คู่จำนวนมาก สัญญาณขัดกันได้ เช่น long s1 / short s2, long s2 / short s3 แต่ short s1 / long s3 จนสร้างพอร์ตที่ทำตามทุกคู่ไม่ได้ · ทางแก้คือบังคับให้สัญญาณเป็น preference relation (ไม่ชอบตัวเอง, ไม่สมมาตร, ถ่ายทอดได้) ซึ่งเรียงลำดับหุ้นได้ | fact | p. 1, 4 |
| 2 | potential method สมมติว่าความชอบระหว่างคู่ = ผลต่างของ utility รายหุ้น แล้วหา utility ด้วย least squares บน incidence matrix ของ graph · ได้ u* = (1/N)·Bᵀρ คือ utility ของหุ้นแต่ละตัวมาจากผลรวมสัญญาณของทุกคู่ที่หุ้นนั้นอยู่หารด้วย N | fact | p. 5, 17–18 |
| 3 | Theorem 1: potential method เป็นตัวประมาณที่ไม่เอนเอียง และ variance ลดลงเมื่อ N เพิ่ม **ถ้า** noise ของแต่ละคู่ไม่ correlate กัน · ภาคผนวกแสดงด้วย simulation ว่าถ้า noise correlate กัน variance ไม่ลดถึงศูนย์แม้ N เพิ่ม | fact | p. 5–6, 21–22 Figure C.1 |
| 4 | สัญญาณของคู่: z-score ของ log(p_i / p_j) เทียบค่าเฉลี่ยและ SD จาก 60 วันก่อนหน้า โดยคำนวณสถิติถึงวัน t−1 เท่านั้น · spread แบบ 1:1 ไม่มี hedge ratio | fact | p. 8–9 |
| 5 | ขั้นแปลง graph: ตัดเส้นที่ |ρ*| < κ = 3 → เหลือเฉพาะหุ้นที่ไม่มีเส้นเข้า (long) หรือไม่มีเส้นออก (short) → เก็บ n = m = 20 ตัวบนและล่างตาม utility · น้ำหนักตาม |u*| (UP) หรือเท่ากัน (EW) ฝั่ง long และ short รวมเป็นศูนย์ | fact | p. 6–8 Table 1 |
| 6 | momentum decorator: ถือสถานะไว้จนกว่า utility ของหุ้นนั้นเปลี่ยนเครื่องหมายหรือเป็นศูนย์ · ระยะถือยาวขึ้นถึงราว 23 วัน จากที่ส่วนใหญ่ไม่กี่วัน | fact | p. 7–8, 10–11 Figure 2 |
| 7 | การทดลอง: หุ้นสหรัฐ N = 553 ตัว ราคารายวัน 1990–2019 · ต้นทุน 0.1% · ส่งคำสั่งที่ราคาเปิดวันถัดไป · rebalance ทุกวัน ลงทุนเต็มทุกวัน · สุ่มชุดหุ้น B = 100 ชุดขนาด 50 และ 250 · ทุก backtest ใช้พารามิเตอร์ชุดเดียว · paper ไม่ระบุแหล่งข้อมูลราคาและวิธีได้รายชื่อ 553 ตัว | fact | p. 3, 8 Table 1 |
| 8 | Table 2 (UP + momentum decorator, excess return ต่อปี median และช่วง 95%): 50 หุ้น −0.54% (−5.4%, 7.05%) t −0.14 · 250 หุ้น 8.95% (5.14%, 11.49%) t 2.74 · 553 หุ้น 14.03% SD 18.95% t 3.94 | fact | p. 10 Table 2 |
| 9 | Figure 3–5 (อ่านจากภาพ): UP ให้ผลตอบแทนเฉลี่ยสูงกว่า EW ทุกกรณี · momentum decorator เพิ่มผลตอบแทนที่ 50 และ 250 หุ้น แต่ลดลงที่ 553 หุ้น (UP ราว 0.20 → UP w/ M ราว 0.14) · decorator ลด SD ทุกกรณี และลด turnover รายวันจากราว 0.7–0.96 เหลือราว 0.3–0.4 | fact | p. 12–13 Figure 3–5 |
| 10 | regression บน Fama-French 5 factors (553 หุ้น n = 7,037): long-short α 0.063 (UP) · 0.045 (EW) · 0.039 (UP w/ M) · 0.023 (EW w/ M) · β ตลาด 0.248–0.260 · adjusted R² 0.04–0.09 · paper ไม่บอกหน่วยของ α | fact | p. 13–14 Table 3 |
| 11 | ผู้เขียนตีความว่า: ผลดีขึ้นเมื่อหุ้นมากขึ้น สอดคล้องกับ limited attention hypothesis (Jacobs & Weber 2015 อ้างผ่าน paper นี้) · ทนต่อการเลือกชุดหุ้นเมื่อมี 250 ตัวขึ้นไป · ทนต่อต้นทุนสูง · ไวต่อปัจจัยเสี่ยงระบบน้อย · และยอมรับว่าพอร์ต zero-investment ไม่จำเป็นต้อง market neutral | interpretation (ของผู้เขียน) | p. 3, 10, 13–15 |
| 12 | u* = (1/N)·Bᵀρ คือค่าเฉลี่ยของ z-score ทุกคู่ที่หุ้นนั้นอยู่ ซึ่งเป็นแนวเดียวกับการรวม vote ของ triangulation ใน [[popquants-statistical-arbitrage-workshop-2026]] (p. 33–34) แต่ใช้ทุกคู่ใน universe ไม่ใช่เฉพาะคู่ที่เลือก · และการตัดที่ |z| ≥ 3 ทำหน้าที่คล้ายตัวกรอง Depth / Consistency | interpretation (ของเรา) | p. 5–7 |
| 13 | สมมติฐาน noise ไม่ correlate ของ Theorem 1 ขัดกับโครงสร้างของปัญหา: หุ้นแต่ละตัวอยู่ใน N − 1 คู่ คู่ที่ใช้หุ้นร่วมกันจึงมี noise ร่วม (แบบเดียวกับ covariance ที่ [[qureshi-2024-graphical-matching]] พิสูจน์ใน Theorem 2 p. 8) · ผู้เขียนแสดงเองว่า noise ที่ correlate ทำให้ variance ไม่ลดถึงศูนย์ (p. 22) · ผลที่ดีขึ้นเมื่อหุ้นมากขึ้นจึงอาจมาจากมีตัวเลือกสุดขั้วมากขึ้นสำหรับ 20 ตัวบนและล่าง มากกว่าจากการประมาณที่แม่นขึ้น | interpretation (ของเรา) | p. 5–6, 10, 22 |
| 14 | ผลน่าจะดีเกินจริง: ไม่มีการแบ่ง in-sample / out-of-sample และไม่บอกว่าเลือก κ = 3, 60 วัน, 20 ตัวอย่างไร · bootstrap สุ่มหุ้นแต่ไม่สุ่มช่วงเวลา · ไม่บอกแหล่งข้อมูลหรือว่ารายชื่อ 553 ตัวเป็นรายชื่อ ณ แต่ละวันหรือไม่ (survivorship) · β ตลาดราว 0.25 แปลว่าไม่ได้ market neutral | interpretation (ของเรา) | p. 8, 10, 14 Table 3 |
| 15 | ทิศของสัญญาณไม่ชัด: ρ บวกหมายถึง p_i แพงขึ้นเทียบ p_j (p. 9) และหุ้นที่ ρ* ≥ 0 กับทุกตัวถูกเลือกเป็น long (p. 6) ซึ่งถ้าใช้ตามตัวอักษรจะเป็นการซื้อตัวที่แพงขึ้น (momentum) ไม่ใช่ mean reversion · paper ไม่ได้บอกว่ากลับเครื่องหมายตอนไหน | open question | p. 4, 6, 9 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของ WP = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ราคารายวันของหุ้นสหรัฐ 553 ตัว 1990–2019 (abstract บอกว่าเป็นหุ้นใน S&P 500 ราว 500 ตัว) · ไม่ระบุแหล่งข้อมูลหรือการจัดการหุ้นที่เข้าออกดัชนี (p. 1, 3, 8)
- **ช่วงเวลา:** 1990–2019 ช่วงเดียว · Table 3 มี n = 7,037 วัน (p. 8, 14)
- **สัญญาณคู่:** z-score ของ log price ratio 1:1 เทียบค่าเฉลี่ยและ SD 60 วันถึง t−1 · ประเมินทุกคู่ใน universe (p. 9, 17)
- **รวมสัญญาณ:** potential method บน preference graph → utility รายหุ้น · ตัด |ρ*| < 3 · ตัดหุ้นกลาง · เลือก 20 ตัวบน/ล่าง · momentum decorator (p. 5–8)
- **พอร์ต:** long-short zero investment น้ำหนักตาม |u*| หรือเท่ากัน · rebalance ทุกวัน (p. 7–8)
- **ต้นทุน:** 0.1% ซึ่งผู้เขียนบอกว่าสูงกว่าที่งาน pairs trading ส่วนใหญ่ใช้ (0.05% ตามที่อ้าง Avellaneda & Lee) · เทรดที่ราคาเปิดวันถัดไป (p. 8)
- **ความทนทาน:** สุ่มชุดหุ้น 100 ชุด ขนาด 50 และ 250 · regression บน FF5 (p. 8, 13)

## ใช้กับงานเราอย่างไร
- เป็นทางเลือกที่สามของการจัดการหุ้นที่อยู่หลายคู่ ต่อจาก matching ([[qureshi-2024-graphical-matching]]) ที่ห้ามหุ้นซ้ำ และกลุ่มที่ไม่ทับกัน ([[jin-2023-correlation-clustering]]) · Šarić รวมทุกคู่เป็นคะแนนรายหุ้นแล้วเทรดรายหุ้น ซึ่งเป็นแนวเดียวกับ triangulation ที่ workshop สอน (claim 12) (interpretation เรา)
- เกี่ยวกับโปรโตคอล v1 ใน [[statarb-research]]:
  - **spread:** ใช้ 1:1 และสถิติถึง t−1 ตรงกับที่โปรโตคอล v1 ร่างไว้ (ข้อ 6) · เทรดราคาเปิดวันถัดไป เข้มกว่าที่โปรโตคอลกำหนด (ราคาปิดวัน t รับผลวัน t+1)
  - **คู่ที่ใช้:** paper ใช้ทุกคู่ใน universe ไม่ได้เลือกคู่ · ถ้าเราใช้คะแนนคู่จาก 13F หรือ graph ([[H-002]]–[[H-005]]) แทนการใช้ทุกคู่ ต้องดูว่า potential method ยังใช้ได้กับ graph ที่ไม่ครบทุกเส้นหรือไม่ (paper อ้างว่าใช้กับวิธีสร้างคู่ใดก็ได้ p. 3, 14)
  - **ต้นทุน:** 0.1% ต่อครั้งสูงกว่า 5 bps ที่โปรโตคอลร่างไว้ (ข้อ 7)
- ต่างจากงานของเรา: paper ไม่มี out-of-sample ส่วนโปรโตคอล v1 บังคับ (ข้อ 4)

## Open questions
- ทิศของสัญญาณ (claim 15): long หุ้นที่แพงขึ้นหรือถูกลงเทียบคู่ ต้องดูฉบับตีพิมพ์หรือโค้ดของผู้เขียน
- หน่วยของ α ใน Table 3 (รายวันหรือรายปี) และตัวไหนมีนัยสำคัญ (ตัวหนาหายไปในข้อความที่ดึงจาก PDF)
- รายชื่อ 553 หุ้นมาจากไหน และรวมหุ้นที่ถูกถอดหรือล้มละลายหรือไม่
- ถ้าใช้เฉพาะคู่ที่ผ่านการเลือก (เช่น mutual top-K จาก 13F) แทนทุกคู่ potential method ยังให้คะแนนที่ดีกว่าการเฉลี่ย vote แบบ triangulation หรือไม่
- ผลหลังปี 2019 และในช่วงที่แยกจากช่วงที่ใช้ออกแบบ

## เกี่ยวข้องกับ
- concept: [[pair-selection]] · [[statistical-arbitrage]] · [[mean-reversion]]
- บทความ: [[saric-2024-preference-graph-explained]]
- project: [[statarb-research]]
