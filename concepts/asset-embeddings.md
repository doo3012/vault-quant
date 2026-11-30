---
type: concept
title: "Asset embeddings จากข้อมูลการถือหุ้น (13F + Word2Vec)"
summary: "แทนหุ้นแต่ละตัวด้วยเวกเตอร์ที่เรียนจากการถือร่วมกันในพอร์ตสถาบัน (13F) แล้วใช้ cosine similarity เลือกคู่หุ้นสำหรับ StatArb · ใช้เลือกคู่ ไม่ได้พยากรณ์ราคา"
aliases: ["Word2Vec", "13F", "Form 13F", "stock embeddings", "co-holdings", "cosine similarity", "mutual top-K"]
model: "claude-opus-5-5"
tags: [concept]
created: 2026-11-30
---

# Asset embeddings จากข้อมูลการถือหุ้น (13F + Word2Vec)

## นิยาม
มองแต่ละพอร์ตสถาบันเป็นหนึ่ง "ประโยค" และหุ้นแต่ละตัวเป็นหนึ่ง "คำ" แล้วฝึก Word2Vec ให้หุ้นที่ปรากฏในบริบทเดียวกันบ่อยได้เวกเตอร์ที่ชี้ไปทางใกล้กัน
([[popquants-statistical-arbitrage-workshop-2026]] p. 67, 70, 84)

## ทำไมสำคัญ
ปัญหาของ pairs trading ไม่ได้อยู่ที่สูตร z-score อย่างเดียว แต่อยู่ที่การเลือกคู่ วิธีนี้เลือกคู่จากพฤติกรรมของผู้ถือหุ้นแทนชื่ออุตสาหกรรม
([[popquants-statistical-arbitrage-workshop-2026]] p. 64 interpretation ผู้เขียน)

## สิ่งที่เรารู้ตอนนี้
- Form 13F เป็นรายงานการถือครอง ณ สิ้นไตรมาสที่เผยแพร่ภายหลัง ไม่ใช่ข้อมูล real-time และไม่ใช่รายการซื้อขายทุกคำสั่ง
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 65)
- โค้ดของ workshop ฝึก Word2Vec ใหม่จากศูนย์ทุกไตรมาสด้วย Gensim ขนาดเวกเตอร์ 48 และใช้ CUSIP เป็นคำ ไม่ใช้โมเดล pretrained
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 70, 72, 77)
- เลือกคู่ด้วย cosine similarity ในเวกเตอร์ต้นฉบับ (ไม่ใช่ระยะในภาพ PCA) และเก็บเฉพาะคู่ที่ต่างอยู่ใน top-K ของกันและกัน (mutual top-K)
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 88–89)
- ผู้สอนเตือนว่าพอร์ตไม่มีลำดับแบบประโยค ผลจึงขึ้นกับวิธีเรียงหุ้นและขนาด window ([[popquants-statistical-arbitrage-workshop-2026]] p. 78 interpretation ผู้เขียน)
- Word2Vec ทำหน้าที่เลือกแค่ "ใครเทียบกับใคร" ส่วนการเลือก long / short มาจาก z-score และ vote และหุ้นที่ถูกเลือกสองฝั่งไม่จำเป็นต้องเป็นคู่ mutual top-K เดียวกัน
  ([[popquants-13f-word2vec-strategy3-2026]] p. 8, 13, 18 · ยืนยัน [[popquants-statistical-arbitrage-workshop-2026]] p. 81)
- โค้ดสอนของ Strategy 3 ใช้ universe 4 หุ้น ([[popquants-13f-word2vec-strategy3-2026]] p. 18) ยังไม่รู้ว่าผล backtest ปี 2026 ใน workshop มาจากโค้ดเดียวกันหรือไม่
- ยังไม่มีหลักฐานใน vault ว่าการเลือกคู่ด้วยวิธีนี้ดีกว่า baseline เพราะผลที่มีเป็นช่วงเดียวไม่มี out-of-sample
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 82, 97 interpretation เรา)

### วิธีต้นทางของ Word2Vec
- Word2Vec มาจากสองสถาปัตยกรรมใน [[mikolov-2013-word2vec]]: CBOW เดาคำกลางจากค่าเฉลี่ยของคำรอบข้าง (ลำดับในบริบทไม่มีผล) และ Skip-gram เดาคำรอบข้างจากคำกลาง ([[mikolov-2013-word2vec]] p. 4–5)
- Skip-gram สุ่มระยะบริบทระหว่าง 1 ถึง C ทำให้คำไกลถูกใช้ฝึกน้อยกว่าคำใกล้ ([[mikolov-2013-word2vec]] p. 4–5) · ถ้าใช้กับพอร์ต ลำดับที่เรียงหุ้นจึงมีผล สอดคล้องกับข้อเตือนของ PopQuants
  ([[mikolov-2013-word2vec]] p. 4–5 · [[popquants-statistical-arbitrage-workshop-2026]] p. 78 interpretation เรา)
- ฉบับต้นทางใช้ hierarchical softmax ส่วน negative sampling ที่ workshop ตั้ง `negative=6` มาจากงานต่อยอดที่ยังไม่ได้ ingest ([[mikolov-2013-word2vec]] p. 3, 11 · [[popquants-statistical-arbitrage-workshop-2026]] p. 77)
- คุณภาพเวกเตอร์ขึ้นกับขนาดข้อมูลและมิติพร้อมกัน paper ใช้ข้อมูลหลายร้อยล้านถึงหลายพันล้านคำ ([[mikolov-2013-word2vec]] p. 6–7 Table 2) ส่วน 13F ใน workshop มีคำศัพท์ไม่เกิน 3,000 CUSIP
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 71) ยังไม่มีหลักฐานว่าข้อมูลขนาดนี้พอ (interpretation เรา)
- paper วัดผลด้วยงานภาษาเท่านั้น ไม่มีการทดสอบกับข้อมูลที่ไม่ใช่ข้อความ ([[mikolov-2013-word2vec]] p. 5–10)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | pipeline 13F → Word2Vec → cosine → mutual top-K พร้อมพารามิเตอร์ที่ใช้ และผล backtest ปี 2026 หนึ่งช่วง | p. 63–98 |
| [[mikolov-2013-word2vec]] | เพิ่ม | วิธีต้นทาง: CBOW / Skip-gram, hierarchical softmax, วัดด้วยคำถามเปรียบเทียบคำ · Skip-gram ดีที่สุดด้าน semantic | p. 3–7 |
| [[popquants-13f-word2vec-strategy3-2026]] | ยืนยัน | Word2Vec เลือกคู่เท่านั้น การตัดสิน long/short มาจาก z-score + vote · universe สอน 4 หุ้น | p. 8, 13, 18 |

## ข้อมูลที่ขัดกัน
(ยังไม่มี)

## คำถามที่ยังเปิด
- ถ้าสลับลำดับหุ้นในพอร์ต หรือเปลี่ยน seed คู่ที่ได้เปลี่ยนไปแค่ไหน (ผู้สอนเสนอไว้ p. 78)
- negative sampling ทำงานอย่างไร และต่างจาก hierarchical softmax ใน [[mikolov-2013-word2vec]] แค่ไหน ต้อง ingest paper NIPS 2013 (มีไฟล์ใน `raw/pdf/mikolov-2013-phrases.pdf`)
- เทียบกับ baseline ที่ง่ายกว่า เช่น co-holdings matrix หรือ GICS ได้ผลต่างกันหรือไม่

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[look-ahead-bias]]
