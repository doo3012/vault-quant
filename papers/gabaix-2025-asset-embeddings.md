---
type: paper
citekey: gabaix-2025-asset-embeddings
title: "Asset Embeddings"
authors: ["Xavier Gabaix", "Ralph S. J. Koijen", "Robert J. Richmond", "Motohiro Yogo"]
year: 2025
journal: ""
doi: "10.3386/w33651"
url: "https://www.nber.org/papers/w33651"
working_paper: "NBER Working Paper 33651 · April 2025 · 10.3386/w33651"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เสนอ asset embeddings จาก holdings ของกองทุน (PCA/recommender, Word2Vec, BERT) · อธิบาย relative valuation ได้ดีกว่า firm characteristics มาก แต่ comovement ต้องใช้มิติสูงจึงชนะ FF5+momentum · ไม่มีการทดสอบกลยุทธ์เทรดหรือ expected returns"
model: "claude-opus-5-5"
tags: [paper, embeddings, asset-pricing]
created: 2026-11-30
---

# Asset Embeddings

> อ่านจาก NBER Working Paper 33651 (April 2025) `raw/pdf/gabaix-2025-asset-embeddings-wp.pdf` 58 หน้า sha256 `2ab4b5e141d9…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ตัวเลขและข้อสรุปอาจต่างจากฉบับตีพิมพ์ในอนาคต · เวอร์ชันก่อนหน้าปี 2023 ใช้ชื่อ *Asset and Investor Embeddings* (ตาม `reading-list.md`)
> · ตัวเลขที่อ้างคัดจากเนื้อความ ไม่ได้อ่านค่าจากกราฟแท่ง

## สรุป 3 บรรทัด
- ผู้เขียนสร้างโมเดลที่บอกว่า holdings ของนักลงทุนสะท้อนข้อมูลทุกอย่างที่นักลงทุนใช้ แล้วประมาณ "asset embedding" ของแต่ละบริษัทจาก holdings ด้วยวิธีแบบ NLP สามกลุ่ม คือ recommender system (PCA), Word2Vec และ BERT (WP p. 2–3, 7–9)
- บน relative valuation embeddings 4 มิติอธิบายได้เกิน 50% เทียบกับ firm characteristics 4 ตัวที่ 15% (WP p. 4, 26) · บน return comovement characteristics 6 ตัวได้ 5.3% และ embeddings ต้องใช้มิติสูงจึงแซงได้ที่ 7.2% (WP p. 30–31)
- Word2Vec และ BERT ทำได้ดีที่สุดในการทายหุ้นที่ถูกซ่อนในพอร์ตกองทุน แต่ recommender system ดีกว่าในอีกสองงาน ผู้เขียนสรุปว่าแต่ละงานเหมาะกับโมเดลต่างกัน (WP p. 4, 31–33)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ในโมเดลของผู้เขียน log dollar holding = investor embedding · asset embedding + fixed effects และ asset embeddings ระบุได้เมื่อนักลงทุนมีกลยุทธ์ต่างกันพอ ผู้เขียนจึงสรุปว่า holdings มีข้อมูลที่เกี่ยวข้องกับราคาทั้งหมด ซึ่งข้อมูลบัญชีหรือข้อความไม่มีการรับประกันแบบนี้ | interpretation (ของผู้เขียน) | WP p. 2, 7–9 |
| 2 | Word2Vec ใน paper เรียงหุ้นในพอร์ตจากน้ำหนักมากไปน้อย ซ่อนตำแหน่งที่ k แล้วทายจากหุ้นใน context window ด้วยค่าเฉลี่ยของเวกเตอร์ (CBOW ตามเชิงอรรถ 2) · ทางเลือกคือเรียงตาม active weight หรือการ rebalance (เชิงอรรถ 3) | fact | WP p. 10, 12–13 |
| 3 | ผู้เขียนระบุข้อจำกัดของ Word2Vec สองข้อ: ลำดับใน context window ไม่มีผล และเวกเตอร์ไม่เปลี่ยนตามบริบท เช่น Apple ควรถูกมองเป็นบริษัทฮาร์ดแวร์ในพอร์ตที่มี Dell และ Intel แต่เป็นผู้ให้บริการ content ในพอร์ตที่มี Netflix | interpretation (ของผู้เขียน) | WP p. 10 |
| 4 | ข้อมูล: holdings ระดับกองทุนจาก FactSet (mutual funds, ETFs, closed-end, variable annuity) และ hedge funds จาก 13F รายไตรมาส 2005.Q1–2022.Q4 · ตัด micro/nano cap · เก็บหุ้นที่มีผู้ถืออย่างน้อย 20 ราย และนักลงทุนที่ถืออย่างน้อย 20 หุ้น | fact | WP p. 22, 55–56 |
| 5 | เวอร์ชันก่อนหน้าใช้แค่ข้อมูลระดับสถาบันจาก 13F ซึ่งได้ผลดีแต่แพ้ข้อมูลระดับกองทุน ผู้เขียนคาดไว้แล้วเพราะ holdings ที่ละเอียดกว่าให้ embedding ที่แม่นกว่า | fact | WP p. 22 เชิงอรรถ 9 |
| 6 | benchmark สามตัวใช้ข้อมูลไตรมาสเดียว: relative valuation (out-of-sample R² แบ่งบริษัท 80/20) · return comovement (embedding ไตรมาส t−1 อธิบายผลตอบแทนรายเดือนไตรมาส t) · managed portfolio (ทายหุ้นตำแหน่งที่ 2 ที่ถูกซ่อน แบ่งนักลงทุน 90/10) | fact | WP p. 18–21 |
| 7 | relative valuation: embeddings 4 มิติอธิบายได้เกิน 50% · characteristics 4 ตัว (beta, asset growth, profitability, dividend-asset) ราว 15% · 128 มิติด้วย ridge + cross validation เกิน 70% · เพิ่ม characteristics เข้าไปช่วยได้น้อย | fact | WP p. 4, 26–27 |
| 8 | return comovement: market beta 2% · characteristics 6 ตัว (FF5 + momentum) 5.3% · embeddings 10 มิติแพ้ characteristics · RS-L-Min ที่มิติสูงสุดถึง 7.2% · embeddings + characteristics ดีกว่า characteristics อย่างเดียวทุกโมเดล | fact | WP p. 30–31 |
| 9 | managed portfolio: Word2Vec 26% (base) และ 29% (large) · characteristics และ recommender systems ต่ำกว่า 20% · PS-BERT จาก 35% ที่ 4 มิติเป็นเกิน 60% ที่มิติสูง · กราฟของ benchmark นี้ใช้ตัวอย่างไตรมาสเดียวคือ 2022.Q4 | fact | WP p. 31–33 Figure 11–12 |
| 10 | text embeddings จาก Cohere และ OpenAI ทำได้แย่บน relative valuation และทดสอบได้แค่ 2022.Q4 เพราะเป็น snapshot ปัจจุบันที่มี look-ahead bias · หุ้นที่ใกล้ Citigroup ตาม OpenAI มี Cigna และ Caci ซึ่งแค่ชื่อขึ้นต้นด้วย "C" หรือ "Ci" | fact | WP p. 24, 26–29 Table 2 |
| 11 | ผู้เขียนบอกตรงๆ ว่าใช้ Word2Vec และ transformer โดยไม่มีการรับประกันทางสถิติ (unbiasedness, consistency, optimality) มีเฉพาะ PCA ที่มีทฤษฎี asymptotic รองรับ | fact | WP p. 21 |
| 12 | embeddings ระบุได้แค่ถึงการ scale และหมุน (rotation) จึงเทียบข้ามไตรมาสตรงๆ ไม่ได้ · ผู้เขียนเสนอเพิ่ม penalty ‖x_t − x_{t−1}‖² เพื่อเชื่อมไตรมาส (ยังไม่ได้ทดสอบใน paper) | fact | WP p. 39, 53 |
| 13 | ผู้เขียนเสนอการใช้งานที่ยังไม่ได้ทดสอบ: สร้าง factor จากหุ้นตัวอย่าง (เช่น COVID: long United Airlines short Zoom แล้วหาหุ้นที่คล้ายกัน) · stress testing · ตรวจ crowded trades ด้วย investor embeddings | interpretation (ของผู้เขียน) | WP p. 4–5, 35–38 |
| 14 | paper ไม่ได้ทดสอบกลยุทธ์เทรด pairs trading หรือการพยากรณ์ผลตอบแทนเฉลี่ย ผู้เขียนเองบอกว่าการทดสอบผลตอบแทนเฉลี่ยต้องใช้ข้อมูลหลายสิบปี · ผลที่ใกล้งานเราที่สุดคือ comovement ซึ่งบอกว่าหุ้นที่ embedding ใกล้กันเคลื่อนไหวไปด้วยกัน แต่ไม่ได้บอกว่าส่วนต่างของคู่จะกลับสู่ค่าเฉลี่ย | interpretation (ของเรา) | WP p. 18–20, 30–31 |
| 15 | คำอธิบายข้อที่สามเรื่องช่องว่างระหว่าง RS-L-Min กับ PS-BERT เขียนว่า "RS-L-Min model may outperform" ทั้งที่บริบทคือ PS-BERT ชนะ น่าจะพิมพ์ผิด | open question | WP p. 33 |

เลขหน้า: WP p. = pdf page − 1 (หน้าปกไม่มีเลข หน้า abstract ไม่มีเลข เนื้อหาเริ่ม WP p. 2 ที่ pdf page 3)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** FactSet Ownership Data ระดับกองทุน + hedge funds จาก 13F · ราคาและ characteristics จาก Jensen et al. (2023) บน CRSP/Compustat (อ้างผ่าน paper นี้) · 2005.Q1–2022.Q4 รายไตรมาส (WP p. 22, 55–56)
- **universe:** หุ้นสหรัฐที่ไม่ใช่ micro/nano cap · ผู้ถือ ≥ 20 ราย · นักลงทุนถือ ≥ 20 หุ้น · ตัดพอร์ตที่หุ้นตัวเดียวเกิน 75% (WP p. 22, 56)
- **โมเดล:** recommender systems 5 แบบที่ต่างกันที่การจัดการตำแหน่งศูนย์ (RS-Binary, RS-Ranks, RS-L-0, RS-L-Min, RS-L) · Word2Vec (CBOW, เรียงตามน้ำหนัก) · PS-BERT และ OS-BERT (4 attention layers, 2 heads, context 62 สินทรัพย์, mask 15%) (WP p. 11–17, 24)
- **คู่แข่ง:** placebo (เวกเตอร์สุ่ม) · market beta · characteristics · text embeddings จาก Cohere และ OpenAI (WP p. 23–24 Table 1)
- **การวัดผล:** out-of-sample R² และ log likelihood เทียบการเดาสุ่ม · ridge regression ปรับ penalty ด้วย ten-fold cross validation (WP p. 19–21)
- ไม่มีกลยุทธ์เทรด ไม่มีต้นทุนการเทรด ไม่มีผลตอบแทนของพอร์ต

## ใช้กับงานเราอย่างไร
- เป็นงานวิชาการที่ใกล้ [[H-002]] ที่สุดในตอนนี้ และเป็นแหล่งที่ใช้ Word2Vec กับ holdings แบบเดียวกับ Strategy 3 ของ PopQuants ([[popquants-statistical-arbitrage-workshop-2026]] p. 63–98)
- ให้ baseline สำหรับ H-002 ได้โดยตรง: placebo embedding · firm characteristics · industry · PCA/recommender system (RS-L-Min ดีที่สุดในสองงาน)
- ต่างจาก PopQuants:
  - **ระดับข้อมูล:** paper ใช้ระดับกองทุนและพบว่าดีกว่าระดับสถาบันจาก 13F (WP p. 22) ส่วน PopQuants ใช้ 13F ระดับผู้ยื่น
  - **สถาปัตยกรรม:** paper ใช้ CBOW เรียงตามน้ำหนักพอร์ต ส่วน PopQuants ใช้ Skip-gram (`sg=1`) เรียงตาม Active Tilt ซึ่งเทียบได้กับทางเลือกในเชิงอรรถ 3 (WP p. 12)
  - **สิ่งที่วัด:** paper วัด valuation, comovement, การทายพอร์ต ไม่ได้วัด mean reversion หรือผลตอบแทนของ pairs trading
- ข้อสังเกต: ผลของ comovement รองรับว่าคู่ที่เลือกจาก embedding น่าจะเคลื่อนไหวด้วยกัน ซึ่งเป็นเงื่อนไขแรกของ pairs trading แต่ยังต้องทดสอบเองว่าส่วนต่างกลับสู่ค่าเฉลี่ยและทำกำไรหลังต้นทุน (interpretation ของเรา)

## Open questions
- ใช้ embedding ที่ชนะบน comovement (RS-L-Min มิติสูง) เลือกคู่จะได้คู่ที่ mean revert ดีกว่า Word2Vec หรือไม่ paper ไม่ได้ทดสอบ
- ข้อมูลระดับกองทุนแบบ FactSet ไม่ฟรี ถ้าใช้แค่ 13F ระดับผู้ยื่น ประสิทธิภาพลดลงเท่าไร (paper บอกแค่ว่าแย่กว่า ไม่ให้ตัวเลข WP p. 22)
- ข้อความ WP p. 33 น่าจะพิมพ์ผิด (claim 15) ต้องตรวจกับฉบับใหม่กว่า
- ฉบับตีพิมพ์ (ถ้ามี) ตัวเลขเปลี่ยนหรือไม่

## เกี่ยวข้องกับ
- concept: [[asset-embeddings]] · [[look-ahead-bias]]
- บทความ: [[gabaix-2025-asset-embeddings-explained]]
- paper ที่ paper นี้อ้าง: [[mikolov-2013-word2vec]] · [[mikolov-2013-phrases]]
- hypothesis: [[H-002]]
