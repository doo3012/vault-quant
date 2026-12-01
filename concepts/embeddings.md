---
type: concept
title: "Embeddings (dense และ sparse)"
summary: "เวกเตอร์ตัวเลขที่แทนคำ เอกสาร หรือสิ่งของ · sparse (one-hot, BoW, TF-IDF) มิติสูง ตีความง่าย ไม่จับความหมาย · dense (word2vec, GloVe, BERT) มิติต่ำ จับความหมายแต่ตีความยาก · asset embeddings คือการนำแนวคิดนี้มาใช้กับหุ้น"
aliases: ["embedding", "word embeddings", "dense embeddings", "sparse embeddings", "one-hot encoding", "bag-of-words", "TF-IDF", "GloVe", "BERT"]
model: "claude-opus-5-5"
tags: [concept]
created: 2026-12-01
---

# Embeddings (dense และ sparse)

## นิยาม
เวกเตอร์ตัวเลขที่แทนข้อมูล เช่น คำ ประโยค หรือเอกสาร เพื่อให้คำนวณความสัมพันธ์ได้ ([[acumen-dense-sparse-embeddings-2024]] Understanding Embeddings)
แบ่งได้สองแบบตามลักษณะเวกเตอร์ คือ sparse และ dense

## ทำไมสำคัญ
การเลือกคู่หุ้นด้วยข้อมูลการถือหุ้นใน [[H-002]] คือการเลือกว่าจะวัดความคล้ายของหุ้นจากข้อมูลดิบที่เป็น sparse หรือจาก dense embedding ที่เรียนมา ดูการใช้กับหุ้นใน [[asset-embeddings]]

## สิ่งที่เรารู้ตอนนี้
- **sparse:** ค่าส่วนใหญ่เป็นศูนย์ มิติสูง แต่ละมิติแทน feature เดียว เช่น one-hot, bag-of-words, TF-IDF ([[acumen-dense-sparse-embeddings-2024]] Introduction to Sparse Embeddings)
  คำที่ความหมายใกล้กันเป็นเวกเตอร์ตั้งฉากใน one-hot จึงไม่มีข้อมูลความสัมพันธ์ (Limitations of Sparse Embeddings)
- **dense:** มิติต่ำ (บทความภาพรวมบอกว่ามัก 50–1,000) ข้อมูลกระจายทุกมิติ คำที่ความหมายใกล้กันมีเวกเตอร์ใกล้กัน ([[acumen-dense-sparse-embeddings-2024]] Key Characteristics of Dense Embeddings)
- วิธีสร้าง dense embedding ที่ vault มีต้นฉบับแล้ว: CBOW และ Skip-gram ([[mikolov-2013-word2vec]] p. 4–5) · negative sampling และ subsampling ([[mikolov-2013-phrases]] p. 3–5)
  · GloVe และ BERT รู้จักผ่าน [[gabaix-2025-asset-embeddings]] (WP p. 13–17, 53) และ [[acumen-dense-sparse-embeddings-2024]] เท่านั้น ยังไม่ได้อ่านต้นฉบับ
- การแลกกันระหว่างสองแบบที่บทความภาพรวมเสนอ (ตีความได้ vs จับความหมาย / generalize) เป็นความเห็นของผู้เขียน ไม่มีหลักฐานเชิงทดลองในบทความ
  ([[acumen-dense-sparse-embeddings-2024]] Performance Trade-offs interpretation ผู้เขียน)
- "dense generalize ดีกว่า" ไม่ได้เป็นจริงทุกงาน: asset embeddings มิติต่ำยังแพ้ firm characteristics บน return comovement จนกว่าจะเพิ่มมิติ
  ([[gabaix-2025-asset-embeddings]] WP p. 30–31 · interpretation เรา)
- จำนวนมิติขึ้นกับงาน: บทความภาพรวมบอกว่ามัก 50–1,000 มิติ ([[acumen-dense-sparse-embeddings-2024]]) การทดลองของ [[mikolov-2013-word2vec]] ใช้ตั้งแต่ 20 ถึง 1000 มิติ (p. 7–9 Table 2, 4, 6) ส่วน asset embeddings ใช้ 4–128 มิติ ([[gabaix-2025-asset-embeddings]] WP p. 23)
- หลักฐานเชิงทดลองในงานค้นข้อความ: dense encoder ขนาดคงที่ (BERT) จับการซ้อนของคำแบบตรงตัวได้แย่ลงเมื่อเอกสารยาวขึ้น และแพ้ BM25 (sparse) บนงานที่ต้องการการซ้อนของคำ
  · ทฤษฎีชี้ว่ามิติที่ต้องใช้เพิ่มตามความยาวเอกสาร ([[luan-2021-sparse-dense]] p. 1–5, 9, 16 Table 3)
- **hybrid:** รวมคะแนน sparse กับ dense แบบเชิงเส้นด้วยน้ำหนัก λ ตัวเดียวที่ปรับบน development set ชนะทั้งสองส่วนประกอบในงานค้น และได้เปรียบมากขึ้นเมื่อเอกสารยาวขึ้น ([[luan-2021-sparse-dense]] p. 8–10)
- เมื่อใช้นอกโดเมนที่ฝึก (zero-shot) dense หลายตัวแพ้ BM25 โดยเฉลี่ยบน 18 ชุดข้อมูล ระบบที่ดีกว่า BM25 คือ re-ranking ด้วย cross-encoder, ColBERT และ docT5query ([[thakur-2021-beir]] p. 6–7 Table 2)
  แต่ในชุดการเงิน FiQA-2018 dense ที่ฝึกดี (TAS-B 0.300) ชนะ BM25 (0.236) ([[thakur-2021-beir]] p. 7) · ผลขึ้นกับงานและโดเมน
- การเลือก cosine หรือ dot product เปลี่ยนผลได้มาก และ cosine ชอบดึงเอกสารที่สั้นกว่า ([[thakur-2021-beir]] p. 21 Appendix H)
- ชุดประเมินที่สร้างด้วยระบบ lexical ลำเอียงไปทาง lexical: dense ได้คะแนนเพิ่มเมื่อตรวจผลที่ไม่เคยถูกตัดสิน ([[thakur-2021-beir]] p. 8–9 Table 4)
- โมเดลเดียวให้ได้ทั้ง dense, sparse และ multi-vector แล้วรวมคะแนนด้วยน้ำหนัก ([[chen-2024-m3-embedding]] p. 2321) · บนเอกสารยาว sparse ชนะ dense ราว 10 คะแนน (62.2 vs 52.5) และ hybrid ดีที่สุด (65.0) ([[chen-2024-m3-embedding]] p. 2325 Table 3)
  ยืนยันทิศทางเดียวกับ [[luan-2021-sparse-dense]] ว่าเอกสารยาวเอื้อ sparse
- น้ำหนัก hybrid ที่ดีต่างกันมากตามงาน (เน้น dense 1 : 0.3 บนการค้นภาษาเดียว · เน้น sparse 0.2 : 0.8 บนเอกสารยาว) และ paper ไม่ได้บอกวิธีเลือก ([[chen-2024-m3-embedding]] p. 2323–2325)
  ถ้าใช้ hybrid ต้องกำหนดวิธีเลือกน้ำหนักล่วงหน้า (interpretation เรา)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[acumen-dense-sparse-embeddings-2024]] | เพิ่ม | นิยามและตารางเปรียบเทียบ sparse vs dense 6 มิติ (ความเห็นผู้เขียน ไม่มีการทดลอง) | Key Differences (ภาพ) · Performance Trade-offs |
| [[mikolov-2013-word2vec]] | ยืนยัน | ที่มาของ CBOW และ Skip-gram ซึ่งบทความภาพรวมสรุปไว้ถูกต้อง | p. 4–5 |
| [[gabaix-2025-asset-embeddings]] | แย้ง (บางส่วน) | dense มิติต่ำไม่ได้ชนะทุกงาน และ asset embeddings ใช้มิติต่ำกว่าช่วงที่บทความภาพรวมบอก | WP p. 23, 30–31 |
| [[luan-2021-sparse-dense]] | แย้ง | หลักฐานเชิงทดลองว่า dense ขนาดคงที่แพ้ BM25 ได้เมื่อเอกสารยาวและงานต้องการการซ้อนของคำ · hybrid ดีที่สุด | p. 1–2, 8–10, 16 Table 3 |
| [[thakur-2021-beir]] | ยืนยัน | dense ไม่ได้ดีกว่าทุกงาน: บน 18 ชุดข้อมูลนอกโดเมน dense ทุกตัวแพ้ BM25 โดยเฉลี่ย แต่ชนะในชุดการเงิน FiQA | p. 6–7 Table 2, p. 21 |
| [[chen-2024-m3-embedding]] | ยืนยัน | sparse ได้เปรียบบนเอกสารยาว · hybrid ชนะแบบเดี่ยว · น้ำหนัก hybrid ขึ้นกับงาน | p. 2321, 2323–2325 |

## ข้อมูลที่ขัดกัน
| เรื่อง | ฝั่งที่ 1 | ฝั่งที่ 2 |
|---|---|---|
| dense generalize ดีกว่า sparse / characteristics | dense generalize ดีกว่าโดยทั่วไป ([[acumen-dense-sparse-embeddings-2024]] Model Generalization, เผยแพร่ 2024-08-30, ไม่มีหลักฐานประกอบ) | บน return comovement asset embeddings 10 มิติแพ้ characteristics 6 ตัว ต้องเพิ่มมิติจึงชนะ ([[gabaix-2025-asset-embeddings]] WP p. 30–31, เผยแพร่ April 2025) |

ยังไม่เลือกฝั่ง: บทความภาพรวมพูดถึงงานภาษาทั่วไป ส่วน paper วัดงานการเงินเฉพาะ จึงไม่ได้เทียบสิ่งเดียวกันทีเดียว

เพิ่ม 2026-12-01: [[luan-2021-sparse-dense]] (TACL 2021) ให้หลักฐานเชิงทดลองกับฝั่งที่ 2 ในงานค้นข้อความ ซึ่งเป็นงานภาษาแบบเดียวกับที่บทความภาพรวมพูดถึง · BM25 ชนะ dense ขนาดคงที่บนงานที่ต้องการการซ้อนของคำและเอกสารยาว (p. 1–2, 9) แต่ dense ขนาดใหญ่ชนะบนงานที่ต้องการความหมาย (p. 9–10)
ข้อสรุปที่หลักฐานรองรับตอนนี้คือ "แล้วแต่งาน" ไม่ใช่ "dense ดีกว่าเสมอ" (interpretation เรา)

## คำถามที่ยังเปิด
- hybrid (sparse + dense) ทำอย่างไร และใช้กับการเลือกคู่หุ้นได้หรือไม่ บทความภาพรวมไม่ได้อธิบายวิธี
  (ตอบแล้วบางส่วน 2026-12-01: วิธีที่ [[luan-2021-sparse-dense]] p. 8 ใช้คือรวมคะแนนเชิงเส้นด้วย λ ตัวเดียว · ส่วนการใช้กับคู่หุ้นยังไม่มีหลักฐาน)
- ควร ingest ต้นฉบับของ GloVe และ BERT หรือไม่ ถ้าจะใช้เป็นวิธีเทียบใน [[H-002]]

## เกี่ยวข้องกับ
- [[asset-embeddings]] · [[retrieval-augmented-generation]] · [[luan-2021-sparse-dense-explained]] · [[thakur-2021-beir-explained]] · [[chen-2024-m3-embedding-explained]]
