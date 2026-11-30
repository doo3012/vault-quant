---
type: source
id: popquants-13f-word2vec-strategy3-2026
title: "PopQuants Strategy 3: Vote Explained + Signal Lab (workshop slides)"
doc_type: other
authors: ["PopQuants"]
published:
url: ""
sha256: "be9d0a79ed43f04eb52baa14dc9719344552d03d1bf4532a895927d908102094"
text_origin: text-layer
ocr_by: ""
locator: page
status: ingested
summary: "สไลด์ 18 หน้าอธิบายกฎในโค้ด Strategy 3 ของ PopQuants: vote จาก z-score 60 วัน → ค่าเฉลี่ยไม่ถ่วงน้ำหนัก → กรอง Depth ≥ 1, Consistency > 0.5 → long 1 ตัว short 1 ตัว ±50% หรือ flat · universe สอน 4 หุ้น"
model: "claude-opus-5-5"
tags: [source, statistical-arbitrage, lecture-slides]
created: 2026-11-30
---

# PopQuants Strategy 3: Vote Explained + Signal Lab

> สไลด์ 18 หน้าของ PopQuants (ส่วน "Vote Explained" 6 หน้า + "Signal Lab" 12 หน้า) · ต้นฉบับ `raw/pdf/popquants_statistical_arbitrage_strategy3.pdf`
> (คัดลอกเป็น `raw/sources/popquants-13f-word2vec-strategy3-2026.pdf`) · ขอบเขตที่อ่าน: ทั้งเอกสาร p. 1–18 · เลขหน้าที่อ้างคือเลข PDF
> · ทุกหน้ามีชั้นข้อความ ไม่ต้อง OCR · **ไม่มีวันที่เผยแพร่** ในสไลด์และ metadata จึงเว้น `published` ไว้
> · ทุกหน้าอ้างว่าอธิบาย `popquants_strategy3_2026_teaching.py` / `signals_backtest()` เราไม่มีโค้ดนี้ จึงตรวจได้แค่ว่าสไลด์พูดอะไร ไม่ได้ตรวจว่าโค้ดทำตามนั้นจริง
> · ตัวเลขในสไลด์ทุกหน้าเป็นตัวอย่างสอน สไลด์ระบุเองว่าไม่ใช่ข้อมูล 13F หรือผล backtest จริง (p. 1–6, 10)
> · ตรวจเลขคณิตของตัวอย่าง (ค่าเฉลี่ย vote, Consistency, P&L) ด้วยสคริปต์ python สั้นๆ ตรงกับที่สไลด์พิมพ์ทุกตัว

## สรุป 3 บรรทัด
- สไลด์แยกหน้าที่ชัด: Word2Vec เลือกแค่ "ใครเทียบกับใคร" ส่วน z-score และ vote เป็นตัวตัดสิน long / short (p. 8, 18)
- กฎในโค้ดสอน: vote ±z จากแต่ละคู่ → เฉลี่ยไม่ถ่วงน้ำหนัก → กรอง Depth ≥ 1 และ Consistency > 0.5 → long ตัวคะแนนต่ำสุด short ตัวสูงสุด อย่างละ 50% (p. 3–5, 12–13)
- ถ้าหาไม่ได้ครบสองฝั่งให้ flat ไม่มีโหมดฝั่งเดียว · สถานะวัน t ใช้ผลตอบแทนวัน t+1 · universe สอนมี 4 หุ้น (p. 7, 14, 17–18)

## Claim table
| # | Claim | ประเภท | ที่มา (หน้า / หัวข้อ / นาที) |
|---|---|---|---|
| 1 | vote ไม่ใช่การทำนายทิศทางตลาด แต่เป็นคะแนนจากการเทียบหุ้นสองตัวในคู่เดียวกัน ตัวที่ดูแพงได้ +z (เอนไปทาง short) ตัวที่ดูถูกได้ −z (เอนไปทาง long) | fact | p. 1–2, 6, 9 |
| 2 | spread ของคู่คือ log(ราคา AMAT) − log(ราคา LRCX) แล้วเทียบกับค่าเฉลี่ยและส่วนเบี่ยงเบนย้อนหลัง 60 วันเป็น z-score | fact | p. 1, 9 |
| 3 | Aggregate score ของหุ้นคือค่าเฉลี่ย vote แบบไม่ถ่วงน้ำหนัก · Depth คือจำนวนคู่ที่ให้ vote โดยคู่ที่ไม่มี z-score ใช้งานได้ไม่นับ | fact | p. 3, 11 |
| 4 | Consistency = ค่าสัมบูรณ์ของผลรวมเครื่องหมาย ÷ Depth ต้อง > 0.5 แบบไม่รวมเท่ากับ ตัวอย่าง vote + + + − ได้ 0.50 พอดีและไม่ผ่าน | fact | p. 4, 12 |
| 5 | เกณฑ์ Depth ในโค้ดของ workshop คือ ≥ 1 | fact | p. 4, 12 |
| 6 | จากหุ้นที่ผ่านตัวกรอง เลือกเพียงหุ้นคะแนนต่ำสุด long +50% และคะแนนสูงสุด short −50% ที่เหลือน้ำหนัก 0% แม้จะผ่านเกณฑ์ก็ตาม | fact | p. 5, 13, 15 |
| 7 | ระบบเทรดเมื่อคะแนนต่ำสุด < 0 และคะแนนสูงสุด > 0 เท่านั้น ถ้าเหลือหุ้นผ่านเกณฑ์น้อยกว่า 2 ตัว หรือคะแนนไปทางเดียวกันหมด ให้ flat ไม่มีโหมด long หรือ short ฝั่งเดียว | fact | p. 6–7, 14 |
| 8 | หุ้นที่ long และ short ไม่จำเป็นต้องเป็นคู่ mutual top-K เดียวกัน เพราะเลือกจากคะแนนรวมหลายคู่ | fact | p. 13 |
| 9 | timing: ค่าเฉลี่ยและ SD 60 วันเลื่อนด้วย shift(1) · ประเมิน z ที่ราคาปิดวัน t · ผลตอบแทนวัน t+1 ใช้ target.shift(1) · ต้นทุน turnover × 5 bps | fact | p. 17 |
| 10 | backtest ยังไม่รวม short-borrow, financing, slippage จริง และความเสี่ยงที่สองขาได้ fill ไม่พร้อมกัน | fact | p. 17 |
| 11 | ผู้สอนเตือนว่า dollar-neutral ไม่ได้แปลว่า beta-neutral หรือไม่มีความเสี่ยง และถ้าผิดทางจะขาดทุนทั้งสองขา | interpretation (ผู้เขียน) | p. 15–16 |
| 12 | สไลด์ระบุว่าเป็น "4-stock teaching universe" สำหรับงานวิจัยเท่านั้น ไม่ใช่ระบบส่งคำสั่งจริง | fact | p. 18 |
| 13 | ด้วยกฎนี้ พอร์ตถือหุ้นแค่ 2 ตัวต่อวัน ผลตอบแทนจึงขึ้นกับหุ้นรายตัวมาก ต่างจากบทความ Triangulated ที่สไลด์ workshop สรุปว่าใช้ 25 + 25 ตัว (ดู [[popquants-statistical-arbitrage-workshop-2026]] claim 5) | interpretation (เรา) | p. 5, 13 |
| 14 | ถ้าผล Strategy 3 ปี 2026 ใน workshop (claim 12 ของ [[popquants-statistical-arbitrage-workshop-2026]]) มาจากโค้ดสอนตัวเดียวกันนี้ ผลนั้นมาจาก universe 4 หุ้น แต่ทั้งสองเอกสารไม่ได้ยืนยันว่าเป็นโค้ดเดียวกัน | open question | p. 18 |

## ขัดหรือเสริมกับเอกสารอื่น
- **ยืนยัน** [[popquants-statistical-arbitrage-workshop-2026]]: Strategy 3 ใช้ Word2Vec เลือกคู่ ไม่ใช่พยากรณ์ราคา (p. 81–82 ของเอกสารนั้น) · weight ±0.50 และ flat ถ้าไม่ครบสองฝั่ง (p. 95) · ต้นทุน 5 bps × turnover (p. 96) · rolling window 60 วัน (p. 92)
- **เพิ่มรายละเอียด**: workshop ไม่ได้ระบุเกณฑ์ Depth ของ Strategy 3 (p. 95) เอกสารนี้ระบุว่า ≥ 1 ต่างจากต้นแบบ Strategy 2 (≥ 2, p. 60 ของ workshop) และจากบทความ Triangulated ตามที่ workshop สรุป (≥ 4, p. 35 ของ workshop)
- **ยืนยัน** [[look-ahead-bias]]: lag หนึ่งวันระหว่างสัญญาณกับ position (shift(1) ทั้งสถิติย้อนหลังและ target)

## Open questions
- `popquants_strategy3_2026_teaching.py` ทำตามกฎในสไลด์จริงหรือไม่ ต้องได้โค้ดมาตรวจ
- ผลปี 2026 ใน workshop (p. 97) ใช้ universe และเกณฑ์ชุดเดียวกับเอกสารนี้หรือไม่ (claim 14)
- Depth ≥ 1 แปลว่าหุ้นที่มี vote เดียวก็ผ่าน Consistency ได้เสมอ (1 ÷ 1 = 1.00 ตามสูตรใน p. 4) ตัวกรอง Consistency จึงมีผลเฉพาะหุ้นที่อยู่ในหลายคู่ (interpretation เรา)

## เกี่ยวข้องกับ
- concept: [[statistical-arbitrage]] · [[asset-embeddings]] · [[look-ahead-bias]]
- บทความ: ไม่ได้เขียนบทความแยก (เอกสารสั้นและอธิบายต่อจาก [[popquants-statistical-arbitrage-workshop-2026-explained]])
