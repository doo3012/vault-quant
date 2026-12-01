---
type: paper
citekey: zhu-2026-graph-factor-statarb
title: "Graph-Informed Deep Factor Model for Statistical Arbitrage"
authors: ["Evelyn Zhu", "Mucheng Zhu", "Brendan Martin", "Mihai Cucuringu"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2611.34209"
url: "https://arxiv.org/abs/2611.34209"
working_paper: "arXiv:2611.34209v2 (28 Nov 2026, q-fin.ST) · 22 หน้า · UCLA และ University of Oxford"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "factor model หนึ่งตัวที่ loading ของแต่ละหุ้นมาจาก graph attention บน graph ความสัมพันธ์ของ residual หลังตัด factor หลัก (FADE) + firm characteristics + macro · S&P 500 point-in-time จาก CRSP out-of-sample 2015–2024 ด้วยกฎ s-score ของ Avellaneda–Lee: gross Sharpe 1.78 เทียบ PCA 0.55 และ FF6 0.93 · graph เพิ่ม Sharpe 0.19 จากแบบไม่มี graph · แต่ที่ต้นทุน 5 bps ทุกวิธีติดลบรวม GIDF (−0.43) และเทรดที่ราคาปิดเดียวกับสัญญาณ"
model: "claude-opus-5-5"
tags: [paper, statistical-arbitrage, graph, factor-model, machine-learning]
created: 2026-12-01
---

# Graph-Informed Deep Factor Model for Statistical Arbitrage

> อ่านจาก arXiv v2 ลงวันที่ 28 Nov 2026 (`raw/pdf/zhu-2026-graph-factor-statarb-wp.pdf` 22 หน้า) ที่ session `find-paper` ดาวน์โหลดไว้
> · **basis: working paper** ยังไม่ผ่านการตีพิมพ์ เป็นฉบับที่ออกก่อนวัน ingest เพียงไม่กี่วัน ตัวเลขอาจเปลี่ยนในฉบับถัดไป
> · ผลตอบแทนสะสมใน Figure 2 อ่านจากภาพ · ตัวเลขอื่นคัดจาก Table 2–7 และเนื้อความ

## สรุป 3 บรรทัด
- GIDF คือ factor model หนึ่งตัวที่ loading ของแต่ละหุ้นคำนวณจาก graph attention บน graph ความสัมพันธ์ของผลตอบแทนหลังตัด eigenmode หลักออก (FADE) ร่วมกับ firm characteristics 28 ตัวและ macro จาก FRED-MD แล้วเทรด residual ด้วยกฎ s-score ของ Avellaneda–Lee (p. 1–3, 5–11)
- S&P 500 point-in-time จาก CRSP, out-of-sample 2015–2024 แบบ expanding window: gross Sharpe 1.781 (15.6% ต่อปี vol 8.7% MaxDD −7.8%) เทียบ CAE 1.032, FF6 0.930, PCA 0.550 · แบบไม่มี graph ได้ 1.593 (p. 12–13 Table 2)
- turnover รายวันราว 154% · net Sharpe 1.341 ที่ 1 bp, 0.900 ที่ 2 bp แต่ −0.426 ที่ 5 bp และทุกวิธีติดลบที่ 5 bp (p. 18–19 Table 7)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | GIDF: factor model หนึ่งตัว R = w·f + ε โดย loading w ของแต่ละหุ้นมาจาก graph attention (E-GAT 2 heads) บน graph FADE + firm characteristics 28 ตัว + macro state 178 มิติจาก FRED-MD ที่ย่อด้วย LSTM · ฝึกแยกจากกฎเทรด | fact | p. 1–3, 7–8, 10–11 Table 1 |
| 2 | FADE: correlation แบบ Spearman ถ่วงน้ำหนัก EWMA (window 252 วัน half-life 60 ขนาดตัวอย่างที่มีผลราว 155) → Ledoit–Wolf shrinkage → ตัด eigenmode หลัก (Ahn–Horenstein อย่างน้อย 5 ตัว) → เก็บเพื่อนบ้าน 20 ตัวต่อหุ้นตามขนาด พร้อมเครื่องหมาย → ทำให้สมมาตร | fact | p. 5–7 |
| 3 | loss = เงื่อนไข no-arbitrage แบบ Hansen–Jagannathan (สมมติ risk-free ≈ 0) + loss การ reconstruct ผลตอบแทน + KL ของ attention เข้าหา FADE (น้ำหนัก 0.3 ทั้งสองตัว) · ผู้เขียนระบุว่า objective ไม่ได้บังคับให้ residual กลับสู่ค่าเฉลี่ย ต้องทดสอบนอกตัวอย่าง | fact | p. 9–10 |
| 4 | ข้อมูล: CRSP ม.ค. 2000–ธ.ค. 2024 (6,289 วัน) · S&P 500 ตามรายชื่อในอดีตจากตาราง membership ของ CRSP ผูกด้วย PERMNO · รวม delisting return · 1,069 PERMNO, median 500 ตัวต่อวัน · characteristic ใช้ข้อมูลถึง t−1 | fact | p. 10–11 |
| 5 | การประเมิน: expanding window 5 ชุด ครอบ 2015–2024 (validation 1 ปี test 2 ปีต่อชุด) · hyperparameter เลือกบน validation ของชุดแรกแล้วคงที่ · กฎเทรดเดียวกันทุก model (s-score จาก SD ของ residual 60 วัน เปิด/ปิดแบบ hysteresis) · เปิดสถานะที่ราคาปิดวัน t จาก s-score ที่ใช้ข้อมูลถึงราคาปิดวัน t | fact | p. 10–12 |
| 6 | Table 2 (gross out-of-sample): GIDF Sharpe 1.781 ผลตอบแทน 15.6% vol 8.7% MaxDD −7.8% · GIDF (identity ไม่มี graph) 1.593 · CAE 1.032 · FF6 0.930 · Adversarial SDF 0.789 · Avellaneda–Lee PCA (K = 40) 0.550 · factor analysis 0.524 | fact | p. 12 Table 2 |
| 7 | GIDF เทียบแบบไม่มี graph: Sharpe เพิ่ม 0.165–0.264 ตามเกณฑ์เปิด · p < 0.05 ที่ 3 ใน 5 เกณฑ์ และ p < 0.10 ทุกเกณฑ์ (HAC delta method และ block bootstrap) · PnL รายวันของสองแบบ correlate กันราว 0.96 | fact | p. 13, 15, 18 Table 4 |
| 8 | sensitivity ของ FADE (Table 3): Knn 10 → 1.713 · Kmin 8 → 1.729 · Kmin 15 → 1.686 · half-life 30 → 1.784 · half-life 120 → 1.607 · Knn = 30 ไม่ได้รายงานเพราะ GPU memory ไม่พอ | fact | p. 14 Table 3 |
| 9 | ต้นทุน (Table 7): turnover รายวัน 152–181% (GIDF 154%) · GIDF net Sharpe 1.341 (1 bp), 0.900 (2 bp), −0.426 (5 bp) · FF6 0.521 / 0.112 / −1.115 · ทุกวิธีติดลบที่ 5 bp | fact | p. 18–19 Table 7 |
| 10 | ใช้ predicted return ของ GIDF จัด decile long-short รายวัน: 22.9% ต่อปี Sharpe 1.28 · α ราว 1.80% ต่อเดือน t 3.71–3.84 เทียบ CAPM ถึง FF6 · R² < 1% | fact | p. 16–17 Table 5 |
| 11 | ใช้ SPONGE แบ่ง 10 กลุ่มจาก FADE Laplacian ที่เฉลี่ยบน "training window" แล้วตรึงไว้ตลอด out-of-sample · เปลี่ยนตัวหารของ s-score เป็น SD ระดับกลุ่ม ทำให้ Sharpe ทุกวิธีเพิ่ม GIDF เป็น 1.875 | fact | p. 18 Table 6 |
| 12 | ผู้เขียนตีความว่า: โครงสร้างความสัมพันธ์ระหว่างหุ้นหลังตัด factor มีข้อมูลเรื่อง mean reversion ของ residual รายวัน · ข้อได้เปรียบคงอยู่ทั้งช่วงสงบและช่วงวิกฤต · ยังมีกำไรที่ต้นทุนที่สถาบันจ่ายจริง (ผู้เขียนบอกว่าหลักหน่วย bps ต่ำ) · และ FADE ปรับปรุงสัญญาณเดิมมากกว่าสร้างแหล่งผลตอบแทนใหม่ | interpretation (ของผู้เขียน) | p. 14–15, 18–19 |
| 13 | ผลนี้ใช้กับโปรโตคอล v1 ของเราตรงๆ ไม่ได้: ที่ 5 bps × turnover (ข้อ 7 ของโปรโตคอล) GIDF ติดลบ และการเปิดสถานะที่ราคาปิดเดียวกับสัญญาณเป็นสิ่งที่โปรโตคอลกันไว้ (ข้อ 6) · ข้อได้เปรียบจึงขึ้นกับสมมติฐานต้นทุน ≤ 2 bps และการได้ราคาปิด | interpretation (ของเรา) | p. 12, 19 Table 7 |
| 14 | abstract บอกว่าชนะวิธี deep learning ระดับ state-of-the-art แต่ Table 2 ไม่มี Attention Factors (Epstein et al. 2025) ที่ผู้เขียนเรียกว่า state of the art (p. 2) · และจาก Figure 2 ช่วงก่อนปี 2020 GIDF ไม่ได้นำ ข้อได้เปรียบส่วนใหญ่เกิดจากการกระโดดช่วงมี.ค. 2020 (ผู้เขียนบอกเองว่าจุดแยกคือ COVID p. 14) | interpretation (ของเรา) | p. 1–2, 12, 14 Figure 2 |
| 15 | สองจุดที่อาจมี look-ahead: (ก) macro state m_t "ณ วันเดียวกัน" มาจาก FRED-MD รายเดือน แต่ paper ไม่บอกว่าจัดการความล่าช้าในการเผยแพร่และการแก้ไขข้อมูลอย่างไร (ข) partition ของ SPONGE เฉลี่ยบน "training window" แล้วตรึงไว้ตลอด out-of-sample โดยไม่บอกว่าเป็น window ไหนจาก 5 ชุด | open question | p. 10–12, 18 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของ WP = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** CRSP daily ม.ค. 2000–ธ.ค. 2024 · firm characteristics 28 ตัว (ผลตอบแทนย้อนหลัง, ความผันผวน, สภาพคล่อง, ขนาด, beta ฯลฯ) จัดอันดับในแต่ละวันเป็น [−1, 1] · macro 178 ตัวจาก FRED-MD (p. 10–11 Table 1)
- **universe:** S&P 500 ตามรายชื่อในอดีตจาก CRSP ผูกด้วย PERMNO รวม delisting return (p. 10)
- **ช่วงเวลา:** out-of-sample 2015–2024 จาก expanding window 5 ชุด (p. 11)
- **residual:** factor หนึ่งตัวที่ loading มาจาก GIDF · residual = ผลตอบแทน − f·w (p. 9)
- **สัญญาณ:** s-score = residual ล่าสุดหารด้วย SD ของ residual 60 วัน · เปิด/ปิดตามเกณฑ์ (headline |s| = 1.25) · เปิดที่ราคาปิดวัน t รับผลถึงราคาปิดวัน t+1 (p. 11–12, 15)
- **ต้นทุน:** ผลหลักเป็น gross · Table 7 หัก 1, 2, 5 bps ต่อหน่วยที่ซื้อขาย (p. 12, 18–19)
- **การทดสอบนัยสำคัญ:** HAC delta method และ studentized circular block bootstrap สำหรับผลต่าง Sharpe (p. 15)

## ใช้กับงานเราอย่างไร
- ต่างจากงานอื่นในชุดนี้ตรงที่ไม่ได้เลือกคู่หรือกลุ่ม แต่ใช้ graph ช่วยสร้าง residual ของหุ้นแต่ละตัวแบบ generalized pairs trading ของ [[avellaneda-2010-statistical-arbitrage]] · Cucuringu เป็นผู้เขียนร่วมของ [[jin-2023-correlation-clustering]] และ paper นี้อ้างทั้ง Jin et al. และ [[korniejczuk-2024-graph-clustering]] (p. 4)
- เกี่ยวกับโปรโตคอล v1 ใน [[statarb-research]]:
  - **universe และข้อมูล:** ใช้ PERMNO และรายชื่อ S&P 500 ในอดีต พร้อม delisting return ตรงกับที่โปรโตคอล v1 ข้อ 2–3 ตัดสินให้ใช้รหัสถาวร
  - **ต้นทุน:** ตาราง net Sharpe ตามระดับ bps (Table 7) เป็นรูปแบบเดียวกับ break-even bps ที่ข้อ 9 กำหนดให้รายงาน · ที่ 5 bps ซึ่งเป็นค่าร่างของข้อ 7 ทุกวิธีติดลบ (claim 13)
  - **การทดสอบนัยสำคัญ:** HAC delta method และ block bootstrap ของผลต่าง Sharpe (p. 15) เป็นตัวเลือกสำหรับวิธีคำนวณที่ข้อ 9 ยังเปิดไว้ (interpretation เรา)
  - **baseline:** ablation แบบ identity graph คือการเทียบ "มี graph กับไม่มี graph" ภายใต้ทุกอย่างเหมือนกัน ซึ่งเป็นแบบที่ placebo ในข้อ 8 ต้องการ (interpretation เรา)
- graph ในงานนี้สร้างจากราคา ส่วน [[H-005]] และ [[H-008]] สร้างจาก 13F · ถ้าจะใช้ graph 13F แบบ GIDF ต้องมีกลไกให้ loading ขึ้นกับ graph ซึ่งไกลจากขอบเขตปัจจุบันของโปรเจกต์ (interpretation เรา)

## Open questions
- macro จาก FRED-MD เข้าโมเดลด้วยข้อมูลรุ่นไหน และมีการเลื่อนตามวันเผยแพร่หรือไม่ (claim 15)
- partition ของ SPONGE ที่ตรึงไว้ใน Table 6 มาจาก training window ชุดไหน
- ถ้าเลื่อนการเปิดสถานะไปราคาปิดหรือราคาเปิดวันถัดไป Sharpe เหลือเท่าไร
- GIDF เทียบกับ Attention Factors (Epstein et al. 2025) ภายใต้ข้อมูลและกฎเดียวกันได้ผลอย่างไร
- ถ้าตัดช่วงมี.ค.–มิ.ย. 2020 ออก ส่วนต่างระหว่าง GIDF กับ baseline ยังมีนัยสำคัญหรือไม่
- "predicted return" ที่ใช้จัด decile (claim 10) นิยามจาก s-score หรือจาก factor component · paper ไม่ได้อธิบายชัด

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[community-detection]] · [[look-ahead-bias]] · [[mean-reversion]]
- บทความ: [[zhu-2026-graph-factor-statarb-explained]]
- paper ที่เกี่ยวข้อง: [[avellaneda-2010-statistical-arbitrage]] · [[jin-2023-correlation-clustering]] · [[korniejczuk-2024-graph-clustering]]
- project: [[statarb-research]]
