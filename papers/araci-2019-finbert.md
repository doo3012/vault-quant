---
type: paper
citekey: araci-2019-finbert
title: "FinBERT: Financial Sentiment Analysis with Pre-trained Language Models"
authors: ["Dogu Araci"]
year: 2019
journal: ""
doi: "10.48550/arXiv.1908.10063"
url: "https://arxiv.org/abs/1908.10063"
working_paper: "arXiv:1908.10063v1 (27 Aug 2019) · วิทยานิพนธ์ปริญญาโท University of Amsterdam ลงวันที่ 2019-06-25 · ผู้ควบคุมภายนอกสังกัด Naspers Group · ไม่ใช่งานที่ผ่าน peer review"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "FinBERT = BERT-base ที่ฝึกต่อบนข่าว Reuters ช่วง 2008–2010 แล้ว fine-tune จำแนกประโยคข่าวการเงินเป็นบวก/ลบ/กลาง · Financial PhraseBank accuracy 0.86 F1 0.84 (0.97/0.95 บนประโยคที่ผู้ติดป้ายเห็นตรงกันหมด) · แต่ BERT ที่ไม่ฝึกต่อได้ 0.85/0.84 แทบเท่ากัน · ข้อมูลฝึกมีช่วงวันที่ชัด · ไม่ได้ทดสอบกับราคา"
model: "claude-opus-5-5"
tags: [paper, sentiment, nlp]
created: 2026-12-01
---

# FinBERT: Financial Sentiment Analysis with Pre-trained Language Models

> อ่านจาก arXiv v1 (27 Aug 2019) `raw/pdf/araci-2019-finbert-wp.pdf` 11 หน้า sha256 `ce63c6b90be8…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** เป็นวิทยานิพนธ์ปริญญาโท ไม่ผ่าน peer review ไม่พบฉบับตีพิมพ์
> · pdf page 1 เป็นปกวิทยานิพนธ์ไม่มีเลข · **เลขหน้าที่พิมพ์ = pdf page − 1** · อ่านครบทุกหน้า
> · Figure 2–4 (กราฟ loss, confusion matrix) เป็นภาพ อ่านเฉพาะสิ่งที่เนื้อความบรรยาย

## สรุป 3 บรรทัด
- FinBERT คือ BERT-base ที่ฝึกต่อด้วยข่าวการเงินจาก Reuters (TRC2-financial 46,143 เอกสาร ช่วง 2008–2010) แล้ว fine-tune ให้จำแนกประโยคข่าวการเงินเป็นบวก ลบ หรือกลาง (p. 3–4)
- บน Financial PhraseBank (4,845 ประโยค) ได้ accuracy 0.86 F1 0.84 และบนประโยคที่ผู้ติดป้ายเห็นตรงกันหมดได้ 0.97/0.95 สูงกว่าทุกวิธีที่เทียบ (p. 6 Table 2)
- แต่ BERT ที่ไม่ได้ฝึกต่อบนข่าวการเงินได้ 0.85/0.84 แทบเท่ากัน ผู้เขียนสรุปไม่ได้ว่าการฝึกต่อบนข้อมูลการเงินช่วยจริง (p. 7, 9 Table 4)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | งานนี้เป็นวิทยานิพนธ์ปริญญาโทของ University of Amsterdam ลงวันที่ 2019-06-25 ผู้ควบคุมภายนอกสังกัด Naspers Group และผู้เขียนขอบคุณทีม AI ของ Naspers ที่มอบโครงการนี้ · ไม่มีการกล่าวถึง ProsusAI หรือการเผยแพร่ weights | fact | pdf p. 1 · p. 9 |
| 2 | ขั้นตอน: เริ่มจาก BERT-base (ฝึกบน BookCorpus และ Wikipedia) → ฝึกต่อแบบ masked LM บน TRC2-financial → fine-tune ตัวจำแนกสามคลาสบน Financial PhraseBank | fact | p. 3–5 Figure 1 |
| 3 | TRC2-financial: กรองด้วยคำสำคัญทางการเงินจาก Reuters TRC2 (1.8M ข่าว ช่วง 2008–2010) เหลือ 46,143 เอกสาร มากกว่า 29M คำ ราว 400K ประโยค | fact | p. 4 |
| 4 | Financial PhraseBank: 4,845 ประโยคจากข่าวการเงินใน LexisNexis ติดป้ายโดย 16 คนที่มีพื้นฐานการเงิน ตามความเห็นว่าข่าวจะกระทบราคาหุ้นของบริษัทที่กล่าวถึงอย่างไร · กลาง 59.4% บวก 28.1% ลบ 12.4% · แบ่ง test 20% ได้ชุดฝึก 3,101 ประโยค | fact | p. 4 Table 1 |
| 5 | ตั้งค่า: ความยาวสูงสุด 64 token · learning rate 2e-5 · 6 epoch · ใช้เทคนิคกัน catastrophic forgetting สามแบบ (slanted triangular LR, discriminative fine-tuning, gradual unfreezing) | fact | p. 4–5 |
| 6 | Table 2 (ทั้งชุด / ประโยคที่เห็นตรงกัน 100%): FinBERT accuracy 0.86 / 0.97 F1 0.84 / 0.95 · ULMFit 0.83 / 0.93 · LSTM+ELMo 0.75 / 0.84 · LSTM 0.71 / 0.81 · ตัวเลข LPS, HSC, FinSSLX คัดจาก paper อื่น และ accuracy ของ LPS กับ HSC ผู้เขียนคำนวณเองจาก recall ที่รายงาน | fact | p. 6 Table 2 |
| 7 | ผู้เขียนเตือนเองว่า baseline ที่ทำเอง (LSTM, ULMFit) ไม่ได้ปรับละเอียดเท่า BERT จึงไม่ควรสรุปว่าวิธีหนึ่งดีกว่าอีกวิธีอย่างเด็ดขาด | interpretation (ของผู้เขียน) | p. 5 |
| 8 | FiQA (1,174 ข่าวและทวีต คะแนนต่อเนื่อง): MSE 0.07 R² 0.55 เทียบ 0.40–0.41 ของงานอื่น · แต่ FinBERT วัดด้วย 10-fold CV ขณะที่งานอื่นใช้ชุดทดสอบทางการ จึงเทียบตรงไม่ได้ | fact | p. 5–7 Table 3 |
| 9 | ผลของการฝึกต่อ (Table 4): BERT ไม่ฝึกต่อ 0.85 / F1 0.84 · ฝึกต่อบนชุดฝึก 0.86 / 0.85 · ฝึกต่อบน TRC2-financial 0.86 / 0.84 · ผู้เขียนสรุปว่าต่างกันไม่มาก และไม่สามารถสรุปว่าการฝึกต่อบนข้อมูลการเงินดีกว่าอย่างมีนัยสำคัญ | fact / interpretation (ของผู้เขียน) | p. 7, 9 Table 4 |
| 10 | ใช้ชุดข้อมูลติดป้ายเพียง 250 ตัวอย่าง FinBERT ได้ accuracy ราว 80% และผู้เขียนระบุว่าแซง state of the art เดิมได้ด้วยชุดฝึกราว 500 ตัวอย่าง | fact / interpretation (ของผู้เขียน) | p. 6, 9 Figure 2 |
| 11 | ความผิดพลาดที่พบบ่อยคือประโยคที่ต้องเทียบตัวเลข (เช่น ขาดทุนลดลงจากปีก่อน) และการแยกข้อความกลางกับข้อความที่มีทิศทาง · เนื้อความบอกว่า 73% ของความผิดพลาดอยู่ระหว่าง "positive กับ negative" และอีกคู่ "negative กับ positive" 5% ซึ่งขัดกันเอง | fact / open question | p. 8–9 Figure 4 |
| 12 | "เพิ่ม state of the art 15% ใน accuracy" (p. 9) คือ 0.86 − 0.71 = 0.15 เป็นส่วนต่างเป็นจุดเทียบ LPS/HSC · เทียบ ULMFit ที่ทำเองต่าง 0.03 | interpretation (ของเรา) | p. 6, 9 Table 2 · คำนวณด้วยสคริปต์ด้านล่าง |
| 13 | ป้ายของ PhraseBank คือผลต่อราคาหุ้นของ **บริษัทที่ประโยคกล่าวถึง** ระดับประโยค · การนำคะแนน \|บวก − ลบ\| ของ chunk ไปใช้เป็นน้ำหนักเส้นระหว่างสองบริษัทแบบที่ [[bastakoti-2026-graph-rag-sentiment]] ทำ (p. 3 ของ Bastakoti) จึงเป็นการใช้นอกงานที่ FinBERT ถูกประเมิน · และ FinBERT ฝึกด้วยข้อความยาวไม่เกิน 64 token | interpretation (ของเรา) | p. 4–5 |
| 14 | ผู้เขียนเสนองานต่อคือนำ FinBERT ไปใช้กับผลตอบแทนหุ้นจริง ซึ่งวิทยานิพนธ์ไม่ได้ทำ | interpretation (ของผู้เขียน) | p. 9 |
| 15 | ต่างจากโมเดล GLiNER ใน vault ข้อมูลฝึกของ FinBERT มีช่วงวันที่ชัด (Reuters 2008–2010) จึงประเมินความเสี่ยง look-ahead ได้ · แต่ยังไม่ได้ยืนยันว่า weights ที่ Bastakoti ใช้ (`ProsusAI/finbert`) ฝึกด้วยข้อมูลชุดเดียวกัน | interpretation (ของเรา) / open question | p. 4 |

เลขหน้า: เลขที่พิมพ์ = pdf page − 1 (pdf page 1 = ปกวิทยานิพนธ์)

claim 12 ตรวจด้วย `python -c "print(0.86-0.71, 0.86-0.83, 0.97-0.91, 4845*0.8*0.8)"` ได้ 0.15, 0.03, 0.06 และ 3,100.8 (ผู้เขียนรายงานชุดฝึก 3,101)

## วิธีการ (data, universe, period, signal)
- **ข้อมูลฝึกต่อ:** TRC2-financial จากข่าว Reuters ช่วง 2008–2010 (p. 4)
- **ข้อมูลประเมิน:** Financial PhraseBank 4,845 ประโยค (ไม่ระบุช่วงวันที่ของข่าว) · FiQA Task 1 1,174 ข่าวและทวีต (p. 4–5)
- **ตัววัด:** accuracy, cross-entropy loss, macro F1 (จำแนก) · MSE และ R² (FiQA) · 10-fold CV สำหรับโมเดลที่ทำเอง (p. 5–6)
- **ฮาร์ดแวร์:** AWS p2.xlarge (GPU K80 หนึ่งตัว) (p. 5)
- ไม่มีราคา ผลตอบแทน หรือ signal เทรด

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ถ้าจะถ่วงน้ำหนักเส้นหุ้น–หุ้นด้วย sentiment แบบที่ [[bastakoti-2026-graph-rag-sentiment]] ทำ ดูหน้า [[retrieval-augmented-generation]] และ [[look-ahead-bias]]
- **ข้อดีด้าน look-ahead:** ข้อมูลฝึกต่อมีช่วงวันที่ชัด (2008–2010) ถ้าช่วงทดสอบของเราอยู่หลังปี 2010 ความเสี่ยงที่โมเดลเห็นข่าวช่วงทดสอบต่ำกว่าโมเดลที่ฝึกด้วยข้อความเว็บไม่ระบุวันที่ (interpretation ของเรา) แต่ต้องยืนยันว่า weights ที่ใช้จริงมาจากงานนี้ (claim 15)
- **ข้อจำกัด:** FinBERT วัดผลต่อบริษัทเดียวในประโยคเดียว ไม่ได้วัดความสัมพันธ์ระหว่างสองบริษัท (claim 13) และ BERT ธรรมดาได้ผลแทบเท่ากัน (claim 9)
- ต่างจากงานเรา: เป็นงานจำแนกข้อความ ไม่ได้สร้าง graph ไม่ได้ทดสอบกับราคา

## Open questions
- weights `ProsusAI/finbert` ที่ Bastakoti ใช้มาจากวิทยานิพนธ์นี้หรือไม่ และฝึกด้วยข้อมูลชุดเดียวกันหรือไม่ (ไฟล์นี้ไม่ได้กล่าวถึง)
- Financial PhraseBank มาจากข่าวช่วงไหน (ไม่ระบุ อ้างผ่าน Malo et al. 2014)
- sentiment ระดับประโยคช่วยทำนายผลตอบแทนหรือความสัมพันธ์ระหว่างหุ้นหรือไม่ (ผู้เขียนเสนอเป็นงานต่อ p. 9)
- ตัวเลขใน confusion matrix ที่เนื้อความเขียนขัดกันเอง (claim 11)
- [[kumar-2026-finreflectkg]] บรรยายว่า FinBERT ฝึกบนข่าวการเงินและ SEC filings (p. 3–4 ของ Kumar) แต่วิทยานิพนธ์นี้ฝึกต่อบนข่าว Reuters เท่านั้น (p. 4) ไม่มี SEC filings · Kumar อาจหมายถึงโมเดล FinBERT ตัวอื่นแต่อ้างงานนี้

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[araci-2019-finbert-explained]]
- paper: [[bastakoti-2026-graph-rag-sentiment]] (ใช้ FinBERT ถ่วงน้ำหนักเส้น) · [[kumar-2026-finreflectkg]] (อ้าง FinBERT) · [[li-2025-finkario]] (อ้าง FinBERT)
- hypothesis: [[H-004]]
