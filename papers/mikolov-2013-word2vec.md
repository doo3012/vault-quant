---
type: paper
citekey: mikolov-2013-word2vec
title: "Efficient Estimation of Word Representations in Vector Space"
authors: ["Tomas Mikolov", "Kai Chen", "Greg Corrado", "Jeffrey Dean"]
year: 2013
journal: ""
doi: "10.48550/arXiv.1301.3781"
url: "https://arxiv.org/abs/1301.3781"
working_paper: "arXiv:1301.3781v3 (7 Sep 2013)"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "paper ต้นทางของ Word2Vec: เสนอ CBOW และ Skip-gram ที่ตัด hidden layer ออกจึงฝึกบนข้อมูลหลายพันล้านคำได้ถูกกว่า NNLM · Skip-gram ดีที่สุดด้าน semantic · ฉบับนี้ใช้ hierarchical softmax ไม่มี negative sampling"
model: "claude-opus-5-5"
tags: [paper, word2vec, embeddings]
created: 2026-11-30
---

# Efficient Estimation of Word Representations in Vector Space

> อ่านจากฉบับ arXiv v3 (`raw/pdf/mikolov-2013-word2vec-wp.pdf`, 12 หน้า, sha256 `a44d7e22d200…`) · metadata ตรวจโดย `find-paper` แล้ว (ดู `reading-list.md`)
> · ฉบับนี้เป็น working paper บน arXiv เลขหน้าคือเลขที่พิมพ์ท้ายหน้าของไฟล์ arXiv · **เลขหน้าที่พิมพ์ = pdf page** (หน้า 1 พิมพ์เลข 1)
> · ตัวเลขในตารางคัดจากข้อความที่ PyMuPDF สกัด และตรวจกับประโยครอบข้างแล้ว

## สรุป 3 บรรทัด
- ผู้เขียนเสนอสองสถาปัตยกรรม คือ CBOW (เดาคำกลางจากคำรอบข้าง) และ Skip-gram (เดาคำรอบข้างจากคำกลาง) ที่ตัด hidden layer แบบ non-linear ออกเพื่อให้ฝึกบนข้อมูลใหญ่ได้ (p. 4–5)
- บนชุดทดสอบความสัมพันธ์ของคำที่สร้างขึ้นเอง Skip-gram ได้ semantic accuracy 55% เทียบกับ CBOW 24% และ NNLM 23% เมื่อฝึกบนข้อมูลเดียวกัน (p. 7 Table 3)
- เวกเตอร์ตอบคำถามเชิงเปรียบเทียบได้ด้วยการบวกลบเวกเตอร์แล้วหาคำที่ใกล้ที่สุดด้วย cosine distance เช่น biggest − big + small ใกล้กับ smallest (p. 5)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | เป้าหมายของ paper คือเรียนเวกเตอร์คำคุณภาพสูงจากข้อมูลหลายพันล้านคำและคำศัพท์หลายล้านคำ ซึ่งงานก่อนหน้าฝึกได้ไม่เกินไม่กี่ร้อยล้านคำที่ขนาดเวกเตอร์ 50–100 | fact | p. 1–2 |
| 2 | ต้นทุนการฝึกส่วนใหญ่ของ NNLM มาจาก hidden layer แบบ non-linear ผู้เขียนจึงตัดชั้นนี้ออก โดยยอมให้โมเดลแทนข้อมูลได้แม่นน้อยลงแลกกับการฝึกบนข้อมูลมากขึ้น | interpretation (ของผู้เขียน) | p. 3–4 |
| 3 | CBOW รวม (เฉลี่ย) เวกเตอร์ของคำรอบข้างแล้วเดาคำกลาง ลำดับของคำในบริบทไม่มีผลต่อ projection · ผลดีที่สุดใช้คำก่อนหน้า 4 คำและคำถัดไป 4 คำ | fact | p. 4 |
| 4 | Skip-gram ใช้คำกลางเดาคำภายในระยะ C ทั้งก่อนและหลัง โดยสุ่ม R จาก 1 ถึง C ทุกครั้ง ทำให้คำที่อยู่ไกลถูกใช้น้อยกว่า · การทดลองใช้ C = 10 · ระยะกว้างขึ้นให้เวกเตอร์ดีขึ้นแต่ฝึกช้าลง | fact | p. 4–5 |
| 5 | ทั้งสองโมเดลใช้ hierarchical softmax ที่แทนคำศัพท์เป็น Huffman tree เพื่อลดจำนวน output ที่ต้องคำนวณ · ฉบับนี้ไม่ได้อธิบาย negative sampling | fact | p. 3, 4 |
| 6 | ชุดทดสอบใหม่มีคำถาม semantic 8869 ข้อ และ syntactic 10675 ข้อ นับว่าถูกเฉพาะเมื่อคำที่ใกล้ที่สุดตรงกับคำตอบทุกตัวอักษร คำพ้องความหมายนับเป็นผิด | fact | p. 6 |
| 7 | ที่ขนาด 640 มิติบนข้อมูลเดียวกัน (semantic / syntactic %): RNNLM 9 / 36 · NNLM 23 / 53 · CBOW 24 / 64 · Skip-gram 55 / 59 | fact | p. 7 Table 3 |
| 8 | ความแม่นยำเพิ่มขึ้นช้าลงเมื่อเพิ่มมิติหรือข้อมูลอย่างเดียว ต้องเพิ่มทั้งสองพร้อมกัน (CBOW ที่ 600 มิติ: 24.0% ที่ 24M คำ ถึง 50.4% ที่ 783M คำ) | fact | p. 6–7 Table 2 |
| 9 | บน DistBelief ด้วยข้อมูล Google News 6B คำที่ 1000 มิติ: CBOW total 63.7% ใช้ 2 × 140 (วัน × CPU cores) · Skip-gram total 65.6% ใช้ 2.5 × 125 · NNLM 100 มิติ total 50.8% ใช้ 14 × 180 | fact | p. 9 Table 6 |
| 10 | ฝึกหนึ่ง epoch บนข้อมูลสองเท่าได้ผลเท่ากันหรือดีกว่าฝึกสาม epoch บนข้อมูลเดิม | fact | p. 8 Table 5 |
| 11 | ใน Microsoft Sentence Completion Challenge Skip-gram เดี่ยวได้ 48.0% แพ้ LSA (49%) แต่รวมกับ RNNLMs ได้ 58.9% | fact | p. 9 Table 7 |
| 12 | การหาความสัมพันธ์ใช้เวกเตอร์ผลต่าง เช่น Paris − France + Italy = Rome แต่ตัวอย่างใน Table 8 ถ้าวัดแบบตรงทุกตัวอักษรจะได้ราว 60% และใช้ตัวอย่าง 10 คู่เฉลี่ยกันช่วยเพิ่มความแม่นยำราว 10% | fact | p. 9–10 Table 8 |
| 13 | ผู้เขียนคาดว่าเวกเตอร์คำคุณภาพสูงจะเป็นส่วนประกอบสำคัญของงาน NLP ในอนาคต และ CBOW / Skip-gram น่าจะฝึกได้ถึงระดับล้านล้านคำ | interpretation (ของผู้เขียน) | p. 10 |
| 14 | ทุกการประเมินใน paper เป็นงานด้านภาษา (คำถามเปรียบเทียบคำ, sentence completion) ไม่มีหลักฐานว่าเวกเตอร์จากวิธีนี้ใช้กับข้อมูลที่ไม่ใช่ข้อความ เช่น พอร์ตหุ้น ได้ดีแค่ไหน | interpretation (ของเรา) | p. 5–10 |
| 15 | Skip-gram ให้น้ำหนักคำใกล้มากกว่าคำไกล (claim 4) ดังนั้นถ้านำไปใช้กับพอร์ตที่เรียงหุ้นตามเกณฑ์ใดเกณฑ์หนึ่ง หุ้นที่อยู่ติดกันในลำดับจะถูกนับว่าเป็นบริบทกันมากกว่า ซึ่งตรงกับข้อเตือนของ PopQuants เรื่องลำดับหุ้น | interpretation (ของเรา) | p. 4–5 |

เลขหน้า: เลขที่พิมพ์ท้ายหน้าของฉบับ arXiv = pdf page

## วิธีการ (data, universe, period, signal)
- **ข้อมูลฝึก:** Google News ราว 6B tokens จำกัดคำศัพท์ที่ 1 ล้านคำที่พบบ่อยที่สุด · การทดลองเลือกสถาปัตยกรรมใช้ข้อมูลย่อยและคำศัพท์ 30k คำ (p. 6) · การเทียบสถาปัตยกรรมใช้ LDC corpora 320M คำ คำศัพท์ 82K (p. 7)
- **การฝึก:** SGD และ backpropagation · 3 epochs · learning rate เริ่ม 0.025 ลดลงเชิงเส้นจนใกล้ศูนย์ (p. 7) · การทดลองขนาดใหญ่ใช้ DistBelief + Adagrad แบบ asynchronous 50–100 replicas (p. 4, 8)
- **การวัดผล:** ชุดคำถามความสัมพันธ์ของคำ 5 ประเภท semantic และ 9 ประเภท syntactic (p. 6 Table 1) · ชุดทดสอบ syntactic ของ MSR (p. 7) · Microsoft Sentence Completion Challenge 1040 ประโยค (p. 9)
- **หาคำตอบ:** คำนวณเวกเตอร์จากการบวกลบ แล้วหาคำที่ใกล้ที่สุดด้วย cosine distance โดยตัดคำในคำถามออก (p. 5)
- paper นี้ไม่มี universe หุ้น ช่วงเวลาตลาด signal หรือค่าธรรมเนียม เพราะเป็นงานด้านภาษา

## ใช้กับงานเราอย่างไร
- เป็นที่มาของวิธีที่ PopQuants ใช้เลือกคู่หุ้นใน Strategy 3 ([[popquants-statistical-arbitrage-workshop-2026]] p. 72–77) และเกี่ยวกับ [[H-002]] ในโปรเจกต์ [[statarb-research]] โดยตรง
- ต่างจากงานของเรา:
  - **หน่วยข้อมูล:** paper ใช้ประโยคที่มีลำดับคำตามธรรมชาติ ส่วนพอร์ต 13F ไม่มีลำดับ ต้องเรียงเอง (PopQuants เรียงตาม Active Tilt)
  - **ขนาดข้อมูล:** paper ใช้หลายร้อยล้านถึงหลายพันล้านคำ คำศัพท์ 30k ถึง 1 ล้าน ส่วน workshop จำกัดคำศัพท์ไม่เกิน 3,000 CUSIP และพอร์ตราว 7–8 พันพอร์ตต่องวด ([[popquants-statistical-arbitrage-workshop-2026]] p. 66, 71) Table 2 ของ paper บอกว่าคุณภาพขึ้นกับขนาดข้อมูลมาก
  - **วิธีฝึก output:** paper ใช้ hierarchical softmax ส่วน config ของ workshop ใช้ `negative=6` ซึ่งมาจากงานต่อยอด ([[mikolov-2013-word2vec]] p. 11 อ้างถึงงาน NIPS 2013 ที่กำลังจะตีพิมพ์ เรายังไม่ได้อ่าน)
  - **การวัดผล:** paper วัดด้วยคำถามเปรียบเทียบคำ ส่วนงานเราต้องวัดด้วยผลตอบแทนสุทธิ out-of-sample ของคู่ที่เลือก

## Open questions
- negative sampling ที่ workshop ใช้มีรายละเอียดอย่างไร ต้อง ingest paper NIPS 2013 (`raw/pdf/mikolov-2013-phrases.pdf` อยู่ในเครื่องแล้ว)
  (ตอบแล้ว 2026-11-30: ดู [[mikolov-2013-phrases]] p. 3–4)
- ขนาดข้อมูล 13F (คำศัพท์หลักพัน) พอให้ได้เวกเตอร์ที่คงที่หรือไม่ paper ไม่ได้ทดสอบข้อมูลขนาดนี้
- ควรใช้ CBOW แทน Skip-gram กับพอร์ตหรือไม่ เพราะ CBOW ไม่สนลำดับในบริบท (p. 4) แต่หน้าต่างบริบทยังขึ้นกับตำแหน่ง (interpretation ของเรา)

## เกี่ยวข้องกับ
- concept: [[asset-embeddings]]
- บทความ: [[mikolov-2013-word2vec-explained]]
- hypothesis: [[H-002]]
