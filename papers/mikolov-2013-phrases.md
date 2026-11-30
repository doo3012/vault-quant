---
type: paper
citekey: mikolov-2013-phrases
title: "Distributed Representations of Words and Phrases and their Compositionality"
authors: ["Tomas Mikolov", "Ilya Sutskever", "Kai Chen", "Greg Corrado", "Jeffrey Dean"]
year: 2013
journal: "Advances in Neural Information Processing Systems 26 (NIPS 2013)"
pages: "3111-3119"
doi: "10.48550/arXiv.1310.4546"
url: "https://proceedings.neurips.cc/paper_files/paper/2013/file/9aa42b31882ec039965f3c4923ce901b-Paper.pdf"
working_paper: ""
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "ต่อยอด Skip-gram ด้วย negative sampling, subsampling คำที่พบบ่อย และการเรียน phrase · NEG ชนะ hierarchical softmax ใน word analogy แต่ HS + subsampling ดีที่สุดใน phrase analogy · ผู้เขียนเตือนว่า hyperparameter ที่ดีที่สุดขึ้นกับงาน"
model: "claude-opus-5-5"
tags: [paper, word2vec, embeddings]
created: 2026-11-30
---

# Distributed Representations of Words and Phrases and their Compositionality

> อ่านจากฉบับ proceedings NIPS 2013 (`raw/pdf/mikolov-2013-phrases.pdf`, 9 หน้า, sha256 `9ee42f08c5e6…`) · metadata ตรวจโดย `find-paper` แล้ว (`reading-list.md`)
> · **เลขหน้าที่อ้างคือเลข 1–9 ที่พิมพ์ท้ายหน้าในไฟล์นี้ (= pdf page)** ไฟล์ไม่ได้พิมพ์เลขหน้า proceedings · ตาม metadata ฉบับตีพิมพ์คือ pp. 3111–3119
>   ดังนั้น proceedings p. = เลขที่พิมพ์ + 3110 (ยังไม่ได้เทียบกับฉบับที่มีเลขหน้า proceedings)
> · สูตร (5) เรื่อง subsampling สกัดข้อความได้เพี้ยน ตรวจจากภาพหน้า 4 แล้ว

## สรุป 3 บรรทัด
- ต่อยอด Skip-gram จาก [[mikolov-2013-word2vec]] ด้วยสามเทคนิค: negative sampling (NEG) แทน hierarchical softmax, การทิ้งคำที่พบบ่อยแบบสุ่ม (subsampling) และการรวมคำที่มักอยู่ด้วยกันเป็น phrase (p. 1–2)
- บน word analogy (300 มิติ, ข้อมูลข่าว 1B คำ) NEG-15 ได้ total accuracy 61% เทียบกับ HS-Huffman 47% และ subsampling ทำให้ NEG-5 ฝึกเร็วขึ้นจาก 38 เหลือ 14 นาที (p. 5 Table 1)
- แต่บน phrase analogy HS-Huffman + subsampling ดีที่สุดที่ 47% และผู้เขียนสรุปว่าการเลือก algorithm และ hyperparameter ขึ้นกับงาน (p. 6 Table 3, p. 8)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | paper เสนอการต่อยอด Skip-gram สามเรื่อง: subsampling คำที่พบบ่อย (เร็วขึ้นราว 2x–10x และเวกเตอร์ของคำหายากแม่นขึ้น) · negative sampling ที่ง่ายกว่า NCE · การเรียนเวกเตอร์ของ phrase | fact | p. 1–2 |
| 2 | Skip-gram ที่ปรับแต่งแล้วฝึกบนเครื่องเดียวได้มากกว่า 100 พันล้านคำในหนึ่งวัน เพราะไม่มีการคูณ dense matrix | fact | p. 1 |
| 3 | NEG แทนการคำนวณ softmax เต็มด้วยงาน logistic regression ที่แยกคำเป้าหมายออกจาก k คำที่สุ่มจาก noise distribution · ใช้เฉพาะตัวอย่างที่สุ่ม ไม่ต้องใช้ค่าความน่าจะเป็นของ noise แบบ NCE | fact | p. 3–4 |
| 4 | ค่า k ที่เป็นประโยชน์คือ 5–20 สำหรับชุดข้อมูลเล็ก และ 2–5 สำหรับชุดข้อมูลใหญ่ | fact | p. 4 |
| 5 | noise distribution ที่ดีที่สุดคือ unigram ยกกำลัง 3/4 ซึ่งดีกว่า unigram และ uniform ในทุกงานที่ผู้เขียนลอง | fact | p. 4 |
| 6 | subsampling ทิ้งแต่ละคำด้วยความน่าจะเป็น 1 − √(t / f(w)) โดย f คือความถี่ของคำ และ t ราว 10⁻⁵ · ผู้เขียนบอกว่าเลือกสูตรแบบ heuristic แต่ใช้ได้ดีในทางปฏิบัติ | fact | p. 4–5 |
| 7 | ข้อมูลฝึกคือข่าวภายในของ Google ราว 1B คำ ตัดคำที่พบน้อยกว่า 5 ครั้งออก เหลือคำศัพท์ 692K | fact | p. 5 |
| 8 | word analogy (Skip-gram 300 มิติ) total accuracy ไม่มี subsampling: NEG-5 59% · NEG-15 61% · HS-Huffman 47% · NCE-5 53% · เมื่อใช้ subsampling 10⁻⁵: NEG-5 60% (เวลา 14 นาทีจาก 38) · NEG-15 61% · HS-Huffman 55% | fact | p. 5 Table 1 |
| 9 | phrase สร้างจากคะแนนที่เทียบจำนวนครั้งที่สองคำอยู่ติดกันกับความถี่ของแต่ละคำ หัก δ กันไม่ให้เกิด phrase จากคำหายาก · รัน 2–4 รอบโดยลด threshold เพื่อให้ได้ phrase ยาวขึ้น | fact | p. 6 |
| 10 | phrase analogy (300 มิติ, context 5) ไม่มี / มี subsampling: NEG-5 24 / 27% · NEG-15 27 / 42% · HS-Huffman 19 / 47% ผลของ hierarchical softmax กลับเป็นดีที่สุดเมื่อใช้ subsampling | fact | p. 6 Table 3 |
| 11 | โมเดล phrase ที่ดีที่สุดได้ 72% เมื่อใช้ข้อมูลราว 33B คำ, HS, 1000 มิติ และใช้ทั้งประโยคเป็นบริบท · ลดข้อมูลเหลือ 6B คำได้ 66% (ผู้เขียนตีความจากผลนี้ว่าข้อมูลจำนวนมากสำคัญมาก) | fact | p. 7 |
| 12 | ผู้เขียนอธิบายว่าเวกเตอร์บวกกันได้ความหมาย (เช่น Russian + river ใกล้ Volga River) เพราะเวกเตอร์แทนการกระจายของบริบท ผลบวกจึงเทียบได้กับการคูณสองการกระจายแบบ AND | interpretation (ของผู้เขียน) | p. 7 Table 5 |
| 13 | ผู้เขียนสรุปว่าการเลือก algorithm และ hyperparameter ขึ้นกับงาน และปัจจัยที่มีผลมากที่สุดคือสถาปัตยกรรม ขนาดเวกเตอร์ อัตรา subsampling และขนาด window | interpretation (ของผู้เขียน) | p. 8 |
| 14 | ค่า `negative=6` ที่ PopQuants ใช้อยู่ในช่วง 5–20 ที่ paper แนะนำสำหรับข้อมูลเล็ก ซึ่งเข้ากับขนาดข้อมูล 13F แต่ workshop ไม่ได้ระบุว่าใช้ subsampling หรือไม่ ทั้งที่ paper พบว่ามีผลมากกับความแม่นยำ | interpretation (ของเรา) | p. 4–6 · [[popquants-statistical-arbitrage-workshop-2026]] p. 77 |
| 15 | ข้อ 13 แปลว่าการลองหลายชุด hyperparameter กับข้อมูล 13F ต้องนับเป็นหลาย trial ตามกติกา pack quant ไม่ใช่การปรับจูนฟรี | interpretation (ของเรา) | p. 8 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้า 1–9 = pdf page (proceedings pp. 3111–3119 ตาม metadata)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** ข่าวภายในของ Google ราว 1B คำ คำศัพท์ 692K หลังตัดคำที่พบน้อยกว่า 5 ครั้ง (p. 5) · โมเดล phrase ที่ดีที่สุดใช้ราว 33B คำ (p. 7) · ตาราง nearest neighbours ใช้โมเดลที่ฝึกมากกว่า 30B คำ (p. 8 Table 6)
- **โมเดล:** Skip-gram 300 มิติในการทดลองหลัก · context size 5 ในการทดลอง phrase (p. 6) · เทียบ HS-Huffman, NCE-k และ NEG-k ทั้งมีและไม่มี subsampling (p. 5–6)
- **การวัดผล:** word analogy ชุดเดิมของ [[mikolov-2013-word2vec]] หาคำตอบด้วย cosine distance (p. 5) · phrase analogy ชุดใหม่ 3218 ตัวอย่าง 5 หมวด (p. 6 Table 2)
- paper นี้ไม่มี universe หุ้น ช่วงเวลาตลาด signal หรือค่าธรรมเนียม

## ใช้กับงานเราอย่างไร
- อธิบายพารามิเตอร์ที่ workshop ของ PopQuants ใช้ใน Strategy 3 (`sg=1`, `negative=6`, `min_count=3`, `window=12`) ([[popquants-statistical-arbitrage-workshop-2026]] p. 77) และเกี่ยวกับ [[H-002]] ในโปรเจกต์ [[statarb-research]]
- ต่างจากงานของเรา:
  - **ขนาดข้อมูล:** paper พบว่าข้อมูลมากขึ้นทำให้ผลดีขึ้นชัดเจน (p. 7) ส่วน 13F ใน workshop มีคำศัพท์ไม่เกิน 3,000 CUSIP ([[popquants-statistical-arbitrage-workshop-2026]] p. 71)
  - **subsampling:** ใน paper ช่วยมาก แต่ในพอร์ต 13F หุ้นใหญ่ที่ทุกกองทุนถือ (เทียบได้กับคำว่า "the") อาจทำให้เวกเตอร์ของหุ้นอื่นไม่มีข้อมูล ยังไม่รู้ว่า workshop จัดการหรือไม่ (interpretation ของเรา)
  - **hyperparameter:** paper บอกว่าค่าที่ดีที่สุดขึ้นกับงาน (p. 8) ค่าที่ใช้กับข้อความจึงไม่ได้รับประกันว่าดีกับพอร์ต
- paper ใช้คำว่า "indifference to word order" เป็นข้อจำกัดของเวกเตอร์คำ (p. 1) แต่ในการฝึก บริบทยังขึ้นกับตำแหน่งภายใน window

## Open questions
- workshop ตั้ง `sample` (subsampling) ไว้เท่าไร สไลด์ไม่ได้ระบุ (p. 77 ของ workshop แสดงพารามิเตอร์ไม่ครบ)
- ถ้าใช้ "ทั้งพอร์ต" เป็นบริบท (เทียบกับที่ paper ใช้ทั้งประโยคในโมเดล phrase ที่ดีที่สุด p. 7) ปัญหาเรื่องลำดับหุ้นจะหายไปหรือไม่ (interpretation ของเรา)
- proceedings p. = เลขที่พิมพ์ + 3110 ยังไม่ได้ยืนยันกับไฟล์ที่พิมพ์เลขหน้า proceedings

## เกี่ยวข้องกับ
- concept: [[asset-embeddings]]
- บทความ: [[mikolov-2013-phrases-explained]]
- paper ก่อนหน้า: [[mikolov-2013-word2vec]]
- hypothesis: [[H-002]]
