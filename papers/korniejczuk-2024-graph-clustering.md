---
type: paper
citekey: korniejczuk-2024-graph-clustering
title: "Statistical arbitrage in multi-pair trading strategy based on graph clustering algorithms in US equities market"
authors: ["Adam Korniejczuk", "Robert Ślepaczuk"]
year: 2024
journal: "Working Papers"
doi: "10.33138/2957-0506.2024.9.445"
url: "https://arxiv.org/abs/2406.10695"
working_paper: "arXiv:2406.10695v1 (15 Jun 2024, q-fin.PM) · 33 หน้า · University of Warsaw · SSRN 10.2139/ssrn.4849095"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "replicate กลยุทธ์ clustering ของ Jin et al. แล้วพบว่าต้นทุน 0.05% ทำให้ผลตอบแทนต่อปีเหลือ 2.44% Sharpe 0.28 · ปรับเป็น rebalance ทุก 10 วัน + กรองสัญญาณด้วย ensemble classifier + Kelly ได้ ARC 49% ช่วง out-of-sample 2006–2022 · แต่กำไรส่วนใหญ่มาจากหุ้นสองตัว (ตัดออกแล้วเหลือ 10.7% MDD 51%) และใช้ช่วง out-of-sample ซ้ำในทุก sensitivity analysis"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, clustering, graph, machine-learning]
created: 2026-12-01
---

# Statistical arbitrage in multi-pair trading strategy based on graph clustering algorithms in US equities market

> อ่านจาก arXiv v1 ลงวันที่ 15 Jun 2024 (`raw/pdf/korniejczuk-2024-graph-clustering-wp.pdf` 33 หน้า) ที่ session `find-paper` ดาวน์โหลดไว้
> · **basis: working paper** DOI ใน frontmatter เป็นของชุด Working Papers ตามที่ `find-paper` ตรวจกับ Crossref ไว้ ซึ่งเราไม่ได้เปิดอ่าน ถ้าฉบับนั้นหรือฉบับตีพิมพ์ภายหลังต่างจาก arXiv v1 ตัวเลขอาจเปลี่ยน
> · ภาพ (Figure 2, 8, 13) ดูจากภาพที่ตัดจาก PDF ด้วยกรอบของรูปเอง เพราะ caption อยู่เหนือรูป · ตัวเลขคัดจาก Table 1–17 และตรวจกับเนื้อความ

## สรุป 3 บรรทัด
- ผู้เขียน replicate กลยุทธ์ SPONGEsym ของ [[jin-2023-correlation-clustering]] บนหุ้น S&P 500 ตามรายชื่อในอดีต: ไม่มีต้นทุนได้ 10.24% ต่อปี Sharpe 1.17 ใกล้ต้นฉบับ แต่ต้นทุน 0.05% ต่อครั้งทำให้เหลือ 2.44% Sharpe 0.28 ต่ำกว่า SPY (p. 7 Table 1)
- จึงลดความถี่เป็นทุก 10 วัน ใช้ correlation 30 วัน แล้วกรองสัญญาณด้วย ensemble classifier ที่ฝึกบน 1,500 วันแรก ร่วมกับ Kelly และ take profit / stop loss ที่ลดลงตามเวลา ได้ ARC 49.33% IR* 1.30 ช่วง out-of-sample มี.ค. 2006–ธ.ค. 2022 (p. 8, 19 Table 8)
- แต่เมื่อตัดหุ้นสองตัว (EP และ CPWR) ที่ผู้เขียนพบว่าทำกำไรส่วนใหญ่ ผลเหลือ ARC 10.73% MDD 51.44% และช่วงขาดทุนยาวสุด 9.38 ปี (p. 20, 26 Table 14)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | replication ของ Jin et al. (SPONGEsym, K จาก 90% variance) มี.ค. 2000–ธ.ค. 2022 (ผลตอบแทนต่อปี % / Sharpe / Sortino): ต้นฉบับ 12.20 / 1.10 / 2.01 · ไม่มีต้นทุน 10.24 / 1.17 / 2.09 · ต้นทุน 0.05% 2.44 / 0.28 / 0.49 · SPY 6.48 / 0.33 / 0.51 | fact | p. 7 Table 1 |
| 2 | ในการ replicate ที่มีต้นทุน 0.05% ต้นทุนสะสมสูงกว่ากำไรสุทธิราวสี่เท่า | fact | p. 8 Figure 3 |
| 3 | จุดเริ่มของกลยุทธ์ใหม่: เปลี่ยน rebalance จากทุก 3 วันเป็นทุก 10 วัน และ window ของ correlation สำหรับ clustering จาก 5 เป็น 30 วัน · ผู้เขียนบรรยายว่า Jin et al. ใช้ correlation ของ residual return 60 วัน (p. 3) แต่ในต้นฉบับ 60 วันคือ window ของ β และ correlation ใช้ 5 วัน ([[jin-2023-correlation-clustering]] WP p. 13) | fact | p. 3, 8 |
| 4 | ชุดข้อมูลฝึก classifier: สัญญาณจาก 1,500 วันทำการแรกนับจากต้นปี 2000 (in-sample) · feature 14 ตัว ทั้งจาก graph (degree ในกลุ่มและทั้ง graph, ความหนาแน่น, ขนาดกลุ่ม, จำนวนกลุ่ม) และจากราคา · ป้าย "กำไร" = แตะ take profit T = 4% หรือไม่ขาดทุนเมื่อถึง rebalance · T เลือกให้สองคลาสใกล้สมดุล | fact | p. 9–11 |
| 5 | classifier 5 ตัวปรับ hyperparameter ด้วย grid search บนการแบ่งสุ่ม 80/20 ของ in-sample · HistGradientBoosting ดีสุด (Brier 0.218 precision 0.653) · ensemble soft voting ให้ HistGB น้ำหนักสองเท่า (ผู้เขียนบอกว่าเลือกแบบ heuristic) · เปิดสถานะเมื่อความน่าจะเป็น > 0.6 ซึ่งคือ percentile 90 บน validation | fact | p. 11–16 Table 7 |
| 6 | กติกาพอร์ต: น้ำหนัก Kelly f = 2P − 1 แล้วปรับให้ฝั่ง long และ short รวมเป็นหนึ่ง · take profit 8% × (10 − วันที่ถือ)/10 และ stop loss 5% × (10 − วันที่ถือ)/10 คูณด้วย P · ต้นทุน 0.05% ทั้งตอนเปิดและปิด · ซื้อเศษหุ้นได้ ไม่ต้องวางหลักประกัน short · เปิดและปิดที่ราคาปิดปรับแล้วจาก Yahoo · ไม่มี slippage | fact | p. 5, 17–18, 31 |
| 7 | out-of-sample มี.ค. 2006–ธ.ค. 2022 (Table 8): กลยุทธ์ ARC 49.33% ASD 38.01% IR* 1.30 Sortino 3.38 MDD 31.98% · Jin et al. ที่ต้นทุน 0.05% ARC 1.13% IR* 0.14 · Jin et al. ไม่มีต้นทุน ARC 9.01% IR* 0.96 · SPY ARC 9.12% IR* 0.45 MDD 55.19% | fact | p. 19 Table 8 |
| 8 | กำไรส่วนใหญ่มาจากหุ้นสองตัวที่ paper เรียกว่า 'Emporium Petroleum' (EP) และ 'Ocean Thermal Energy Corp' (CPWR) ซึ่งผู้เขียนบอกว่าผันผวนสูง volume ต่ำถึงปานกลาง · ตัดทั้งสองตัว: ARC 10.73% IR* 0.54 MDD 51.44% MLD 9.38 ปี · ตัด EP: 17.78% · ตัด CPWR: 26.65% | fact | p. 20, 25–26 Table 14 |
| 9 | ต้นทุนต่อครั้ง 0% / 0.05% / 0.075% / 0.1%: ARC 54.55% / 49.33% / 46.78% / 44.27% · IR* 1.43 / 1.30 / 1.23 / 1.16 | fact | p. 24 Table 12 |
| 10 | ไวต่อความถี่ rebalance และ window มาก: 3 วัน & 5 วัน ARC −100% (พอร์ตล้มละลาย) · 10 & 5 16.78% · 15 & 30 9.54% · 10 & 45 37.34% · ไวต่อเกณฑ์ T ที่ใช้ติดป้าย: T = 2% ARC 34.47% · T = 8% ARC 30.57% MDD 68.40% | fact | p. 28–29 Table 16–17 |
| 11 | Kelly และการปรับ take profit / stop loss เปลี่ยนผลน้อย (IR* 1.29–1.31) · ใช้ HistGB ตัวเดียว ARC 31.58% IR* 0.91 · ensemble น้ำหนักเท่ากัน 28.91% IR* 0.76 | fact | p. 21, 23 Table 10–11 |
| 12 | ผู้เขียนตีความว่า: classifier ช่วยปรับปรุงกลยุทธ์ · กลยุทธ์ทนต่อต้นทุน (ต้นทุนเป็นสองเท่า IR* ลดราว 10%) · น้ำหนัก ensemble ที่เลือกเป็นชุดที่ดีที่สุด · การทดสอบ t ของ IR* เทียบ SPY ได้ t = 2118.84 (SE 0.0004, df 4225) จึงมีนัยสำคัญทางสถิติ · และน่าลองกับตลาดที่ผันผวนกว่า เช่น crypto หรือ Russell 2000 | interpretation (ของผู้เขียน) | p. 19–22, 25, 30–31 Table 9 |
| 13 | ช่วง out-of-sample ถูกใช้ซ้ำ: sensitivity analysis ทุกชุด (Table 10–17) รันบนช่วง out-of-sample แล้ว Table 18 นับว่าชุดฐานดีที่สุด · การเปลี่ยนเป็น 10 & 30 วันตัดสินหลังเห็นผล replication ช่วง 2000–2022 ซึ่งรวมช่วง out-of-sample · ผลของชุดฐานจึงไม่ใช่ผล out-of-sample ที่สะอาด | interpretation (ของเรา) | p. 7–8, 22, 30 |
| 14 | t = 2118.84 ใช้เป็นหลักฐานไม่ได้: สูตรหารผลต่างของ IR* รายปีด้วยค่าที่มาจากส่วนเบี่ยงเบนของผลต่างผลตอบแทนรายวัน หน่วยจึงไม่เข้ากัน และไม่ได้คิดจำนวนการลองหลายครั้งใน sensitivity analysis | interpretation (ของเรา) | p. 19–20 Table 9 |
| 15 | หุ้นที่ทำกำไรหลักถูกบรรยายว่า volume ต่ำ ซึ่งแปลกสำหรับสมาชิก S&P 500 · เป็นไปได้ว่าราคาจาก Yahoo ภายใต้ ticker นั้นเป็นของบริษัทอื่นที่ใช้ ticker ซ้ำ ไม่ใช่บริษัทที่อยู่ในดัชนีจริง ซึ่งจะทำให้กำไรส่วนใหญ่มาจากข้อมูลผิด · เรายังไม่ได้ตรวจ | interpretation (ของเรา) | p. 5, 20, 31 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของ WP = pdf page (หน้า 1 ไม่มีเลขพิมพ์)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ราคาปิดปรับแล้วรายวันจาก Yahoo Finance · รายชื่อ S&P 500 ในอดีตจาก GitHub ของ Farrell (2024) เปิดสถานะได้เฉพาะหุ้นที่อยู่ในดัชนี ณ วันนั้น · บางวันมีหุ้นน้อยกว่า 500 ตัวเพราะข้อมูลขาด (p. 5, 31)
- **ช่วงเวลา:** 1 ม.ค. 2000–31 ธ.ค. 2022 · in-sample = 1,500 วันทำการแรก · out-of-sample มี.ค. 2006–ธ.ค. 2022 (p. 1, 9, 19)
- **ขั้น clustering:** SPONGEsym บน correlation 30 วัน · K จาก 90% variance ตาม Jin et al. · rebalance ทุก 10 วัน (p. 7–8)
- **สัญญาณ:** หุ้นที่ผลตอบแทน 5 วันต่ำกว่าค่าเฉลี่ยกลุ่ม → long สูงกว่า → short (ตาม Jin et al. p. 3–4) แล้วเปิดเฉพาะสัญญาณที่ ensemble ให้ความน่าจะเป็นกำไร > 0.6 (p. 15)
- **พอร์ต:** น้ำหนัก Kelly · take profit / stop loss ลดลงตามวันที่ถือและคูณด้วยความน่าจะเป็น · ทบต้น เริ่ม 1,000 ดอลลาร์ (p. 17–18)
- **ต้นทุน:** 0.05% ต่อการเปิดและต่อการปิด · ไม่มี slippage ไม่มีค่ายืมหุ้น (p. 17, 31)
- **ตัววัด:** IR* = ARC / ASD (ผู้เขียนใช้แทน Sharpe) · IR** = ARC² × sign(ARC) / (ASD × MDD) (p. 5–6)

## ใช้กับงานเราอย่างไร
- ตอบ open question ของ [[jin-2023-correlation-clustering]] เรื่องต้นทุนโดยตรง: เมื่อหัก 0.05% ต่อครั้ง กลยุทธ์ของ Jin เหลือต่ำกว่า SPY (claim 1) ยืนยันการตัดสินในโปรโตคอล v1 ข้อ 9 ของ [[statarb-research]] ที่ให้รายงาน turnover และ break-even bps ทุก experiment (interpretation เรา)
- เป็นตัวอย่างของสิ่งที่โปรโตคอล v1 ต้องกัน: ใช้ช่วง out-of-sample เลือกชุดค่า (claim 13), ผลขึ้นกับหุ้นไม่กี่ตัว (claim 8, ตรงกับตัววัด concentration ในข้อ 9), และข้อมูลราคาจากแหล่งที่ ticker อาจเปลี่ยนเจ้าของ (claim 15, ข้อ 2 ยังเปิดเรื่องแหล่งราคา) (interpretation เรา)
- ต่างจากงานของเรา:
  - **การจัดกลุ่ม:** ใช้ correlation ของราคา ส่วน [[H-005]] และ [[H-008]] ใช้ 13F
  - **ML กรองสัญญาณ:** paper ฝึก classifier บนผลตอบแทนของสัญญาณ ซึ่งในโปรโตคอล v1 ทุกชุด hyperparameter และ threshold ต้องนับเป็น trial (ข้อ 10) · ไม่ใช้ LLM จึงไม่มี look-ahead แบบกติกาข้อ 5 ของ pack quant
  - **ต้นทุน:** 0.05% ต่อครั้งเท่ากับ 5 bps ต่อการซื้อหรือขาย ใกล้กับ 5 bps × turnover ที่โปรโตคอล v1 ร่างไว้ (ข้อ 7)
- ข้อมูลรายชื่อ S&P 500 ในอดีตจาก GitHub ของ Farrell (p. 5) เป็นตัวเลือกแหล่ง universe แบบ point-in-time ที่ต้องตรวจก่อนใช้ (interpretation เรา)

## Open questions
- หุ้น 'EP' และ 'CPWR' ในข้อมูลของผู้เขียนเป็นบริษัทเดียวกับที่อยู่ใน S&P 500 ณ วันนั้นหรือไม่ (claim 15) ต้องตรวจราคาและ volume ของ ticker ทั้งสองในช่วงที่เป็นสมาชิกดัชนี
- ผลของชุดฐานบนช่วงเวลาหลังปี 2022 (out-of-sample จริงที่ไม่ได้ใช้ตัดสินใจ) จะเหลือเท่าไร
- การ replicate Jin et al. ใช้ correlation 5 วันตามต้นฉบับ หรือ 60 วันตามที่ผู้เขียนบรรยาย (p. 3, 7) · ตัวเลข "ต้นฉบับ" ใน Table 1 ตรงกับคอลัมน์ 90% Eigen ของ Jin (WP p. 13) แต่เขียนว่าเริ่มมี.ค. 2000 ขณะที่ Jin เริ่มม.ค. 2000
- ต้นทุนเกือบไม่เปลี่ยน ASD (38.01–38.02%) ทั้งที่ ARC ลดลง 10 จุด (Table 12) แปลว่ากลยุทธ์เทรดน้อยมากหรือต้นทุนกระจายสม่ำเสมอ paper ไม่รายงาน turnover
- ถ้าใช้ classifier ชุดเดียวกันกับกลุ่มจาก 13F จะยังมีประโยชน์หรือไม่ หรือ classifier เรียนแค่ว่าหุ้นผันผวนสูงทำกำไรได้มาก (ผู้เขียนเองเสนอให้ลองกับตลาดผันผวน p. 31)

## เกี่ยวข้องกับ
- concept: [[community-detection]] · [[pair-selection]] · [[statistical-arbitrage]] · [[look-ahead-bias]]
- บทความ: [[korniejczuk-2024-graph-clustering-explained]]
- paper ต้นทาง: [[jin-2023-correlation-clustering]]
- project: [[statarb-research]]
