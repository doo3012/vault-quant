---
type: article
title: "สรุปผล graph pair selection ทั้ง 6 ชิ้น"
about: ["[[qureshi-2024-graphical-matching]]", "[[jin-2023-correlation-clustering]]", "[[korniejczuk-2024-graph-clustering]]", "[[saric-2024-preference-graph]]", "[[tatsumura-2023-market-graph]]", "[[zhu-2026-graph-factor-statarb]]", "[[pair-selection]]"]
basis: vault
read_min: 8
status: draft
summary: "คำตอบ ask-wiki: paper ที่ใช้ graph กับ stat arb 6 ชิ้นใช้ graph ต่างกัน (matching, clustering, คะแนนรายหุ้น, เส้นทางอ้อม, สร้าง residual) · ข้อเท็จจริงร่วมคือหุ้นซ้ำหลายคู่เพิ่มความเสี่ยง, industry ได้ผลใกล้ clustering และต้นทุนตัดสินผล · ไม่มีชิ้นไหนพิสูจน์ได้สะอาดว่า graph ทำกำไรหลังต้นทุนนอกตัวอย่าง และไม่มีชิ้นไหนใช้ graph จาก 13F"
project: statarb-research
model: "claude-opus-5-5"
tags: [article, ask-wiki]
created: 2026-12-01
---

# สรุปผล graph pair selection ทั้ง 6 ชิ้น

คำถาม: สรุปผล graph pair selection ทั้ง 6 ชิ้น (ตอบ 2026-12-01 จาก vault เท่านั้น)

ทั้ง 6 ชิ้นอ่านจากฉบับ working paper หรือ arXiv ตัวเลขอาจต่างจากฉบับตีพิมพ์ · ที่มาหลัก: source note ทั้ง 6 ชิ้น, [[pair-selection]], [[statistical-arbitrage]] และ [[statarb-research]]

## ภาพรวม: ใช้ graph ทำอะไร
| paper | graph ใช้ทำอะไร | ข้อมูล | ผลหลัก | ต้นทุน | out-of-sample |
|---|---|---|---|---|---|
| [[qureshi-2024-graphical-matching]] | เลือกชุดคู่ด้วย maximum weight matching ให้หุ้นอยู่ได้คู่เดียว | S&P 500 ม.ค. 2017–พ.ค. 2023 | gross Sharpe 1.23 เทียบ 0.34/0.48 ของ top-250 p-value (p. 20) | 1% ต่อปีต่อหุ้น (p. 18) | ไม่มี |
| [[jin-2023-correlation-clustering]] | แบ่งหุ้นเป็นกลุ่มด้วย signed clustering แล้วเทรดเทียบค่าเฉลี่ยกลุ่ม | CRSP 2000–2022 ราว 600 หุ้น | Sharpe 0.85–1.11 เทียบ FF12 1.08 (WP p. 13) | ไม่หัก | ไม่มี |
| [[korniejczuk-2024-graph-clustering]] | replicate Jin แล้วกรองสัญญาณด้วย ML | Yahoo, S&P 500 ในอดีต 2000–2022 | Jin หลังต้นทุนเหลือ Sharpe 0.28 · กลยุทธ์ใหม่ ARC 49% (p. 7, 19) | 0.05% ต่อครั้ง | มี แต่ใช้ซ้ำ |
| [[saric-2024-preference-graph]] | รวมสัญญาณของทุกคู่เป็นคะแนนรายหุ้นด้วย potential method | หุ้นสหรัฐ 553 ตัว 1990–2019 | excess return 14.03% t = 3.94 (WP p. 10) | 0.1% | ไม่มี |
| [[tatsumura-2023-market-graph]] | หาเส้นทางในกราฟ รวมเส้นทางอ้อมผ่านหุ้นตัวที่สาม (intraday) | 15 หุ้นใน TSE 2017–2022 | simulation 7.5% ต่อปี Sharpe 0.79 (p. 6) | spread จริง + ค่าคอมมิชชัน | ไม่มี |
| [[zhu-2026-graph-factor-statarb]] | ใช้ graph ช่วยกำหนดน้ำหนักต่อ factor ในการสร้าง residual (ไม่ได้ใช้เลือกคู่) | CRSP S&P 500 point-in-time 2015–2024 | gross Sharpe 1.78 เทียบ PCA 0.55 (WP p. 12) | 5 bps แล้วติดลบ −0.43 (WP p. 19) | มี (expanding window) |

## ข้อเท็จจริงที่ได้จากหลายชิ้น (fact)
- **หุ้นตัวเดียวมักอยู่ในหลายคู่**
  - ใน 250 คู่ที่ p-value ต่ำสุด มีคู่ที่ใช้หุ้นร่วมกัน median 1,748 คู่ของคู่ต่อเดือน ถ้าเลือกแบบสุ่มจะคาดว่ามีราว 249.5 ([[qureshi-2024-graphical-matching]] p. 11–12)
  - หุ้นตัวเดียวอยู่ในคู่เฉลี่ยสูงสุด 10.2 คู่ และเกิน 100 คู่ได้ ([[qureshi-2024-graphical-matching]] p. 24)
  - ในแบบจำลองของผู้เขียน สองคู่ที่ใช้หุ้นร่วมกันมี covariance เป็นบวก ([[qureshi-2024-graphical-matching]] Theorem 2 p. 8)
- **ทางแก้ปัญหาหุ้นซ้ำมีสามแบบ**
  - ห้ามซ้ำด้วย matching: turnover เหลือหนึ่งในสาม ([[qureshi-2024-graphical-matching]] p. 22)
  - แบ่งหุ้นเป็นกลุ่มที่ไม่ทับกัน ([[jin-2023-correlation-clustering]] WP p. 8–9)
  - รวมทุกคู่เป็นคะแนนรายหุ้น ([[saric-2024-preference-graph]] WP p. 5)
- **การกรองคู่ด้วย p-value ให้ผลบวกปลอมมาก:** ถ้าใช้ p < 0.01 กับคู่ราว 125,000 คู่ของ S&P 500 โดยไม่แก้ multiple testing จะมีคู่ผ่านโดยบังเอิญราว 1,250 คู่ ([[qureshi-2024-graphical-matching]] p. 10)
- **การจัดกลุ่มตาม industry ได้ผลใกล้ clustering:** FF12 ได้ Sharpe 1.08 และผลตอบแทนมี correlation 0.72–0.75 กับกลยุทธ์ clustering ([[jin-2023-correlation-clustering]] WP p. 13, 16)
- **ต้นทุนเป็นตัวตัดสิน**
  - กลยุทธ์ของ Jin ที่จัดพอร์ตใหม่ทุก 3 วัน เมื่อหักต้นทุน 0.05% ต่อครั้ง ผลตอบแทนลดจาก 10.24% เหลือ 2.44% ต่อปี Sharpe 0.28 และต้นทุนสะสมสูงกว่ากำไรสุทธิราวสี่เท่า ([[korniejczuk-2024-graph-clustering]] p. 7–8)
  - ทุกวิธีในตารางของ Zhu ติดลบที่ 5 bps (turnover รายวัน 152–181%) ([[zhu-2026-graph-factor-statarb]] WP p. 19)
- **ผลดีขึ้นเมื่อ universe ใหญ่ขึ้น:** วิธีของ Šarić ได้ −0.54% เมื่อสุ่มมา 50 หุ้น · 8.95% เมื่อ 250 หุ้น · 14.03% เมื่อ 553 หุ้น ([[saric-2024-preference-graph]] WP p. 10)
- **graph ช่วยเพิ่มได้เมื่อเทียบแบบควบคุมตัวแปร:** แบบมี graph มี Sharpe สูงกว่าแบบไม่มี graph 0.165–0.264 และมีนัยสำคัญทางสถิติที่ p < 0.10 ทุกเกณฑ์ แต่ผลตอบแทนรายวันของสองแบบ correlate กันราว 0.96 ([[zhu-2026-graph-factor-statarb]] WP p. 15, 18)

## ข้อตีความของผู้เขียนเอกสาร (interpretation ผู้เขียน)
- Qureshi: Sharpe จาก simulation ใกล้ค่าทางทฤษฎี จึงยืนยันกรอบทฤษฎีได้ ([[qureshi-2024-graphical-matching]] p. 20)
- Jin: ผลอธิบายด้วย mean reversion ภายใน industry ได้ไม่หมด และไม่ไวต่อการเลือกจำนวนกลุ่ม ([[jin-2023-correlation-clustering]] WP p. 15, 17–18)
- Korniejczuk: กลยุทธ์ทนต่อต้นทุน และ classifier ช่วยปรับปรุงผล ([[korniejczuk-2024-graph-clustering]] p. 30–31)
- Šarić: ผลสอดคล้องกับ limited attention hypothesis ([[saric-2024-preference-graph]] WP p. 10)
- Zhu: FADE ปรับปรุงสัญญาณเดิมมากกว่าสร้างแหล่งผลตอบแทนใหม่ ([[zhu-2026-graph-factor-statarb]] WP p. 18)

## ข้อตีความของเรา (interpretation เรา)
- ไม่มีชิ้นไหนพิสูจน์ได้สะอาดว่า graph ทำกำไรหลังต้นทุนในช่วงนอกตัวอย่าง:
  - สามชิ้นไม่มีช่วง out-of-sample (Qureshi, Jin, Šarić)
  - Korniejczuk ใช้ช่วง out-of-sample ซ้ำในการเลือกค่า ([[korniejczuk-2024-graph-clustering]] claim 13)
  - Tatsumura เทียบการเทรดจริงกับ simulation ด้วยยอดซื้อขาย ไม่ใช่กำไร ([[tatsumura-2023-market-graph]] claim 12)
  - Zhu ติดลบที่ 5 bps และเปิดสถานะที่ราคาปิดเดียวกับสัญญาณ ([[zhu-2026-graph-factor-statarb]] claim 13)
- **กำไรกระจุกในเวลาและในหุ้นไม่กี่ตัว**
  - Qureshi และ Zhu ได้ข้อได้เปรียบส่วนใหญ่จากช่วงมี.ค. 2020 ([[qureshi-2024-graphical-matching]] p. 19 · [[zhu-2026-graph-factor-statarb]] WP p. 14)
  - กำไรของ Tatsumura หยุดเพิ่มหลังต้นปี 2020 ([[tatsumura-2023-market-graph]] Figure 6 p. 6 อ่านจากภาพ)
  - กำไรของ Korniejczuk มาจากหุ้นสองตัว ตัดออกแล้ว ARC เหลือ 10.73% และ MaxDD 51.44% ([[korniejczuk-2024-graph-clustering]] p. 26)
- **คุณภาพข้อมูลต่างกันมาก**
  - Zhu ใช้ CRSP ผูกด้วย PERMNO และรวม delisting return ([[zhu-2026-graph-factor-statarb]] WP p. 10)
  - Korniejczuk ใช้ Yahoo ซึ่ง ticker อาจเปลี่ยนเจ้าของ ([[korniejczuk-2024-graph-clustering]] claim 15 ยังไม่ได้ตรวจ)
  - Šarić และ Qureshi ไม่ได้บอกว่ารายชื่อหุ้นเป็นรายชื่อ ณ แต่ละช่วงเวลาหรือไม่
- **คะแนนรายหุ้นของ Šarić คือแนวเดียวกับ triangulation ที่ workshop สอน:** potential method ให้คะแนนเท่ากับค่าเฉลี่ย z-score ของทุกคู่ที่หุ้นนั้นอยู่ ([[saric-2024-preference-graph]] claim 12) ส่วนทฤษฎีของ Šarić สมมติว่า noise ของแต่ละคู่ไม่ correlate กัน ซึ่งขัดกับ covariance ที่ Qureshi พิสูจน์ ([[saric-2024-preference-graph]] claim 13)

## ข้อมูลที่ขัดกัน
- **clustering มีกำไรหรือไม่:** [[jin-2023-correlation-clustering]] (WP 2023-09-04) สรุปว่ามี จากผล 10–12% ต่อปีก่อนหักต้นทุน ส่วน [[korniejczuk-2024-graph-clustering]] (arXiv 2024-06-15) พบว่าเมื่อหัก 0.05% ต่อครั้งผลเหลือ Sharpe 0.28 สองชิ้นไม่ได้ขัดกันเรื่องตัวเลขก่อนต้นทุน แต่ขัดกันที่ข้อสรุป และใช้ข้อมูลคนละแหล่ง (CRSP กับ Yahoo) บันทึกไว้แล้วใน [[statistical-arbitrage]]
- **spread แบบ 1:1 หรือใช้ β:** Šarić ใช้ 1:1 ([[saric-2024-preference-graph]] WP p. 9) ส่วน Qureshi ใช้ β จาก regression ([[qureshi-2024-graphical-matching]] p. 16) ทั้งสองไม่ได้เทียบสองแบบกันเอง จึงยังตัดสินข้อขัดแย้งใน [[statistical-arbitrage]] ไม่ได้ ดู [[H-001]]

## สิ่งที่นำไปใช้ในโปรเจกต์แล้ว ([[statarb-research]])
- **hypothesis ใหม่ (status: idea):**
  - [[H-007]] ขั้นจับคู่ด้วย matching เทียบกับ mutual top-K
  - [[H-008]] เทรดตามกลุ่มจาก community ของ 13F
  - [[H-009]] กรองสัญญาณด้วย classifier
  - [[H-010]] รวมสัญญาณของคู่เป็นคะแนนรายหุ้น
  - [[H-011]] ถือสถานะจนสัญญาณกลับเครื่องหมาย
- **การตัดสินใจในโปรโตคอล v1:**
  - ข้อ 2: ผูกหุ้นด้วยรหัสถาวร ตรวจความผิดปกติของราคา และใช้ข้อมูลรายงวดทุกชนิดตามวันเผยแพร่
  - ข้อ 8: industry เป็น baseline บังคับ และบังคับ ablation แบบไม่มี graph · มี baseline ตัวเลือกจาก ADF
  - ข้อ 9: รายงาน concentration, turnover, break-even bps, กำไรกระจุกรายหุ้น และผลเมื่อเทรดที่ราคาเปิด t+1 · ทดสอบผลต่าง Sharpe ด้วย HAC delta method และ block bootstrap

## vault ยังไม่มี
- **ฉบับตีพิมพ์ของทั้ง 6 ชิ้น:** ต้องหาฉบับ ICAIF '23 (Jin), *Expert Systems with Applications* (Šarić), *IEEE Access* (Tatsumura) และ Working Papers ฉบับ DOI (Korniejczuk)
- **งานที่อ้างถึงบ่อยแต่ยังไม่ได้อ่านต้นฉบับ:** Gatev, Goetzmann & Rouwenhorst (2006) และ Attention Factors ของ Epstein et al. (2025) ที่ Zhu เรียกว่า state of the art ต้อง `/find-paper` แล้ว ingest
- **graph จาก 13F:** ไม่มีชิ้นไหนใช้ graph ที่สร้างจาก 13F หรือ holdings เลย ทั้ง 6 ชิ้นใช้ราคาทั้งหมด หลักฐานสำหรับ [[H-005]] และ [[H-008]] จึงยังไม่มี
