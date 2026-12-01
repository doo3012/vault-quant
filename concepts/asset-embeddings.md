---
type: concept
title: "Asset embeddings จากข้อมูลการถือหุ้น (13F + Word2Vec)"
summary: "แทนหุ้นแต่ละตัวด้วยเวกเตอร์ที่เรียนจากพอร์ตของนักลงทุนสถาบัน (13F / holdings ระดับกองทุน) · อธิบาย valuation และ comovement ได้ดีตาม Gabaix et al. แต่ยังไม่มีหลักฐานว่าใช้เลือกคู่ pairs trading แล้วทำกำไร"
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

- ในภาษาของ [[embeddings]]: ตาราง holdings (ผู้ยื่น × หุ้น) เป็นข้อมูลแบบ sparse ส่วน Word2Vec และ PCA (RS-L-Min) สร้าง dense embedding จากข้อมูลนั้น
  · baseline แบบ co-holdings วัดความคล้ายบนฝั่ง sparse โดยตรง ([[acumen-dense-sparse-embeddings-2024]] Key Differences (ภาพ) · interpretation เรา)

### หลักฐานเชิงวิชาการจากข้อมูล holdings
- งานวิชาการที่ใช้ embedding จาก holdings โดยตรง: [[gabaix-2025-asset-embeddings]] ใช้ holdings ระดับกองทุน 2005.Q1–2022.Q4 เทียบ recommender system (PCA), Word2Vec และ BERT (WP p. 9–17, 22)
- embeddings อธิบาย relative valuation ได้ดีกว่า firm characteristics มาก (4 มิติเกิน 50% เทียบ 15%) แต่บน return comovement ต้องใช้มิติสูงจึงแซง Fama-French 5 + momentum (7.2% เทียบ 5.3%) ([[gabaix-2025-asset-embeddings]] WP p. 4, 26, 30–31)
- วิธีที่ดีที่สุดขึ้นกับงาน: recommender system ดีกว่าบน valuation และ comovement ส่วน Word2Vec / BERT ดีกว่าบนการทายหุ้นในพอร์ต ([[gabaix-2025-asset-embeddings]] WP p. 4) สอดคล้องกับข้อสรุปเรื่อง hyperparameter ใน [[mikolov-2013-phrases]] p. 8
- holdings ระดับกองทุนให้ผลดีกว่า 13F ระดับสถาบัน ([[gabaix-2025-asset-embeddings]] WP p. 22 เชิงอรรถ 9) ส่วน PopQuants ใช้ 13F ระดับผู้ยื่น ([[popquants-statistical-arbitrage-workshop-2026]] p. 65)
- paper ใช้ Word2Vec แบบ CBOW เรียงตามน้ำหนักพอร์ต ส่วน PopQuants ใช้ Skip-gram เรียงตาม Active Tilt ซึ่ง paper ระบุว่าเป็นทางเลือกได้ ([[gabaix-2025-asset-embeddings]] WP p. 10, 12 เชิงอรรถ 2–3)
- ยังไม่มีงานใน vault ที่ทดสอบว่าคู่หุ้นที่เลือกจาก embedding ทำกำไรใน pairs trading ได้ [[gabaix-2025-asset-embeddings]] วัดแค่ valuation, comovement และการทายพอร์ต (WP p. 18–21 interpretation เรา)

### วิธีต้นทางของ Word2Vec
- Word2Vec มาจากสองสถาปัตยกรรมใน [[mikolov-2013-word2vec]]: CBOW เดาคำกลางจากค่าเฉลี่ยของคำรอบข้าง (ลำดับในบริบทไม่มีผล) และ Skip-gram เดาคำรอบข้างจากคำกลาง ([[mikolov-2013-word2vec]] p. 4–5)
- Skip-gram สุ่มระยะบริบทระหว่าง 1 ถึง C ทำให้คำไกลถูกใช้ฝึกน้อยกว่าคำใกล้ ([[mikolov-2013-word2vec]] p. 4–5) · ถ้าใช้กับพอร์ต ลำดับที่เรียงหุ้นจึงมีผล สอดคล้องกับข้อเตือนของ PopQuants
  ([[mikolov-2013-word2vec]] p. 4–5 · [[popquants-statistical-arbitrage-workshop-2026]] p. 78 interpretation เรา)
- ฉบับต้นทางใช้ hierarchical softmax ส่วน negative sampling ที่ workshop ตั้ง `negative=6` มาจากงานต่อยอดที่ยังไม่ได้ ingest ([[mikolov-2013-word2vec]] p. 3, 11 · [[popquants-statistical-arbitrage-workshop-2026]] p. 77)
- คุณภาพเวกเตอร์ขึ้นกับขนาดข้อมูลและมิติพร้อมกัน paper ใช้ข้อมูลหลายร้อยล้านถึงหลายพันล้านคำ ([[mikolov-2013-word2vec]] p. 6–7 Table 2) ส่วน 13F ใน workshop มีคำศัพท์ไม่เกิน 3,000 CUSIP
  ([[popquants-statistical-arbitrage-workshop-2026]] p. 71) ยังไม่มีหลักฐานว่าข้อมูลขนาดนี้พอ (interpretation เรา)
- negative sampling (ที่ workshop ตั้ง `negative=6`) มาจาก [[mikolov-2013-phrases]]: แยกคำในบริบทจริงออกจาก k คำที่สุ่มด้วย logistic regression · k 5–20 เหมาะกับข้อมูลเล็ก 2–5 กับข้อมูลใหญ่ ([[mikolov-2013-phrases]] p. 3–4)
- subsampling คำที่พบบ่อยช่วยทั้งความเร็วและความแม่นยำของคำหายาก ([[mikolov-2013-phrases]] p. 4–5 Table 1) · workshop ไม่ได้ระบุว่าใช้หรือไม่ ([[popquants-statistical-arbitrage-workshop-2026]] p. 77)
- วิธีที่ดีที่สุดกลับด้านระหว่างงาน: NEG ชนะ hierarchical softmax บน word analogy แต่ HS + subsampling ชนะบน phrase analogy และผู้เขียนสรุปว่า hyperparameter ที่ดีที่สุดขึ้นกับงาน
  ([[mikolov-2013-phrases]] p. 5 Table 1, p. 6 Table 3, p. 8) · ค่าที่ดีกับข้อความจึงไม่ได้รับประกันว่าดีกับพอร์ต (interpretation เรา)
- paper วัดผลด้วยงานภาษาเท่านั้น ไม่มีการทดสอบกับข้อมูลที่ไม่ใช่ข้อความ ([[mikolov-2013-word2vec]] p. 5–10)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | pipeline 13F → Word2Vec → cosine → mutual top-K พร้อมพารามิเตอร์ที่ใช้ และผล backtest ปี 2026 หนึ่งช่วง | p. 63–98 |
| [[mikolov-2013-word2vec]] | เพิ่ม | วิธีต้นทาง: CBOW / Skip-gram, hierarchical softmax, วัดด้วยคำถามเปรียบเทียบคำ · Skip-gram ดีที่สุดด้าน semantic | p. 3–7 |
| [[popquants-13f-word2vec-strategy3-2026]] | ยืนยัน | Word2Vec เลือกคู่เท่านั้น การตัดสิน long/short มาจาก z-score + vote · universe สอน 4 หุ้น | p. 8, 13, 18 |
| [[gabaix-2025-asset-embeddings]] | เพิ่ม | งานวิชาการแรกที่ใช้ holdings สร้าง embedding และเทียบกับ characteristics บน benchmark 3 ตัว · ไม่มีการทดสอบกลยุทธ์เทรด | WP p. 2–33 |
| [[acumen-dense-sparse-embeddings-2024]] | เพิ่ม | กรอบ sparse vs dense: ข้อมูล holdings เป็น sparse, embedding ที่เรียนได้เป็น dense (บทความภาพรวม ไม่มีหลักฐานเชิงทดลอง) | Key Differences (ภาพ) |
| [[mikolov-2013-phrases]] | เพิ่ม | negative sampling, subsampling, phrase · วิธีที่ดีที่สุดขึ้นกับงาน · ข้อมูลมากขึ้นผลดีขึ้น | p. 3–8 |

## ข้อมูลที่ขัดกัน
(ยังไม่มี)

## คำถามที่ยังเปิด
- ถ้าสลับลำดับหุ้นในพอร์ต หรือเปลี่ยน seed คู่ที่ได้เปลี่ยนไปแค่ไหน (ผู้สอนเสนอไว้ p. 78)
- negative sampling ทำงานอย่างไร และต่างจาก hierarchical softmax ใน [[mikolov-2013-word2vec]] แค่ไหน ต้อง ingest paper NIPS 2013 (มีไฟล์ใน `raw/pdf/mikolov-2013-phrases.pdf`)
  (ตอบแล้ว 2026-11-30 จาก [[mikolov-2013-phrases]] p. 3–6 ดู "สิ่งที่เรารู้ตอนนี้")
- workshop ใช้ subsampling (`sample`) หรือไม่ และหุ้นที่เกือบทุกกองทุนถือทำให้เวกเตอร์ของหุ้นอื่นด้อยลงเหมือนคำว่า "the" หรือไม่
- ใช้ embedding แบบ RS-L-Min (ดีที่สุดบน comovement ใน [[gabaix-2025-asset-embeddings]] WP p. 30–31) เลือกคู่จะได้คู่ที่ mean revert ดีกว่า Word2Vec หรือไม่
- เทียบกับ baseline ที่ง่ายกว่า เช่น co-holdings matrix หรือ GICS ได้ผลต่างกันหรือไม่

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[look-ahead-bias]] · [[embeddings]]
