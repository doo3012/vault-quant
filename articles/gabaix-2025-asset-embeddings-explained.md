---
type: article
title: "Asset Embeddings: ใช้พอร์ตของกองทุนแทนตัวหุ้นแบบเดียวกับที่ Word2Vec แทนคำ (Gabaix, Koijen, Richmond, Yogo 2025)"
about: ["[[gabaix-2025-asset-embeddings]]"]
basis: working_paper
read_min: 15
status: draft
summary: "บทความอ่านเข้าใจ: ทำไม holdings จึงเป็นข้อมูลที่ดีสำหรับแทนบริษัท วิธีประมาณ embedding สามแบบ ผลบน benchmark สามตัว และทำไมผลนี้ยังไม่ใช่หลักฐานว่าเลือกคู่ pairs trading ได้ดี"
model: "claude-opus-5-5"
tags: [article, embeddings, asset-pricing]
created: 2026-11-30
---

# Asset Embeddings (Gabaix, Koijen, Richmond, Yogo 2025)

## สรุปสั้นก่อนอ่าน
paper นี้ทำในเชิงวิชาการสิ่งที่ Strategy 3 ของ PopQuants ทำในห้องเรียน คือเอาพอร์ตของนักลงทุนสถาบันมาสร้างเวกเตอร์แทนแต่ละบริษัท
ผู้เขียนแสดงว่าเวกเตอร์เหล่านี้อธิบายความต่างของมูลค่าบริษัทได้ดีกว่า firm characteristics ที่ใช้กันทั่วไปมาก และทายได้ว่ากองทุนถือหุ้นอะไร (WP p. 3–4)
แต่ paper ไม่ได้ทดสอบกลยุทธ์เทรดเลย ถ้าคุณจะใช้กับ pairs trading ส่วนที่ต้องพิสูจน์เองยังเหลืออยู่ครบ

> basis: NBER Working Paper 33651 (April 2025) ยังไม่ผ่าน peer review ตัวเลขอาจเปลี่ยนในฉบับตีพิมพ์ · เลขหน้าในวงเล็บคือเลขที่พิมพ์ของ WP (= หน้า PDF − 1)

## โจทย์มาจากไหน
ในงาน asset pricing เรามักแทนบริษัทด้วย firm characteristics เช่น ขนาด book-to-market กำไร หรือ momentum
ซาเวียร์ กาเบซ์ (Xavier Gabaix) ราล์ฟ คอยเยิน (Ralph S. J. Koijen) โรเบิร์ต ริชมอนด์ (Robert J. Richmond) และโมโตฮิโระ โยโกะ (Motohiro Yogo) ชี้ว่านักลงทุนใช้ข้อมูลมากกว่านั้นมาก
รวมถึงข้อมูลที่นักวิจัยเข้าไม่ถึง และข้อมูลทั้งหมดนั้นไปปรากฏในการตัดสินใจถือหุ้น (WP p. 2, 7)

แนวคิดหลักยืมมาจาก NLP ตรงๆ: เอกสารจัดเรียงคำให้เราเรียน **word embedding** ได้ ฉันใด พอร์ตของนักลงทุนก็จัดเรียงหุ้นให้เราเรียน **asset embedding** (เวกเตอร์ตัวเลขที่แทนบริษัท) ได้ฉันนั้น (WP p. 2, 9)
ผู้เขียนสร้างโมเดลที่ log ของเงินที่นักลงทุนถือหุ้นแต่ละตัวเท่ากับผลคูณของ "investor embedding" (สิ่งที่นักลงทุนชอบ) กับ asset embedding (คุณสมบัติของหุ้น) บวก fixed effects
และแสดงว่าเราระบุ asset embeddings ได้ถ้านักลงทุนมีกลยุทธ์ที่ต่างกันพอ (WP p. 7–8) ข้อสรุปว่า holdings มีข้อมูลครบเป็นผลภายใต้สมมติฐานของโมเดลนี้

## ผู้เขียนทดสอบอะไร
paper เทียบวิธีประมาณ embedding สามกลุ่ม (WP p. 9–17)
กลุ่มแรกคือ **recommender system** ที่ใช้ PCA กับตารางนักลงทุน × หุ้น แบบเดียวกับที่ใช้ทำนายว่าผู้ชมชอบหนังเรื่องไหน ผู้เขียนลองห้าแบบที่ต่างกันตรงวิธีจัดการหุ้นที่นักลงทุนไม่ได้ถือ (WP p. 11–12)
กลุ่มที่สองคือ **Word2Vec** ซึ่งเรียงหุ้นในพอร์ตจากน้ำหนักมากไปน้อย ซ่อนหุ้นหนึ่งตัว แล้วทายจากค่าเฉลี่ยเวกเตอร์ของหุ้นข้างเคียง ผู้เขียนระบุว่าใช้แบบ CBOW (WP p. 10, 12–13)
กลุ่มที่สามคือ **BERT** ซึ่งเป็น transformer ที่ให้เวกเตอร์เปลี่ยนตามหุ้นตัวอื่นในพอร์ต (contextualized embedding) (WP p. 13–17)

![[assets/gabaix-2025-asset-embeddings/wp-p16-figure-1.png]]
*Figure 1 (WP p. 16): หุ้น 10 อันดับแรกของ ARK Innovation ETF ในเดือนกรกฎาคม 2023 โดยหุ้นอันดับ 4 (Zoom) ถูกขีดฆ่า เป็นตัวอย่างงานที่โมเดลต้องทายหุ้นที่ถูกซ่อนจากหุ้นที่เหลือในพอร์ต*

ผู้เขียนบอกข้อจำกัดของ Word2Vec ไว้สองข้อ ข้อแรกคือลำดับภายใน context window ไม่มีผล ข้อที่สองคือหุ้นหนึ่งตัวมีเวกเตอร์เดียวไม่ว่าอยู่ในพอร์ตแบบไหน
เช่น Apple ในพอร์ตที่มี Dell และ Intel ควรถูกมองเป็นบริษัทฮาร์ดแวร์ แต่ในพอร์ตที่มี Netflix ควรถูกมองเป็นผู้ให้บริการ content (WP p. 10) ข้อนี้คือเหตุผลที่ผู้เขียนเพิ่ม BERT เข้ามา

ข้อมูลคือ holdings ระดับกองทุนจาก FactSet (mutual funds, ETFs, closed-end funds, variable annuity funds) และ hedge funds จาก 13F รายไตรมาสตั้งแต่ 2005.Q1 ถึง 2022.Q4
เก็บเฉพาะหุ้นที่มีผู้ถืออย่างน้อย 20 รายและนักลงทุนที่ถืออย่างน้อย 20 หุ้น (WP p. 22, 56)
ผู้เขียนเล่าว่าเวอร์ชันก่อนใช้แค่ข้อมูลระดับสถาบันจาก 13F ซึ่งได้ผลแย่กว่าข้อมูลระดับกองทุน (WP p. 22 เชิงอรรถ 9) ข้อนี้สำคัญกับงานเราเพราะ PopQuants ใช้ 13F

## benchmark สามตัว และวิธีอ่านกราฟ
ผู้เขียนตั้ง benchmark ที่ใช้ข้อมูลไตรมาสเดียวได้ เพื่อให้วัดผลแบบ out-of-sample ได้เรื่อยๆ (WP p. 18)
**Relative valuation** วัดว่า embedding อธิบายมูลค่าตลาดที่เหลือหลังหัก book equity ได้แค่ไหน แบ่งบริษัท 80% ฝึก 20% ทดสอบ
**Return comovement** ใช้ embedding ไตรมาสก่อนอธิบายผลตอบแทนรายเดือนไตรมาสถัดไป
**Managed portfolio** ซ่อนหุ้นที่ใหญ่เป็นอันดับสองในพอร์ตแล้วให้โมเดลทาย (WP p. 18–21)
คู่แข่งที่ใช้เทียบคือเวกเตอร์สุ่ม (placebo) market beta และ firm characteristics ซึ่งในสองงานหลังคือห้าตัวของ Fama-French บวก momentum (WP p. 23–24)

![[assets/gabaix-2025-asset-embeddings/wp-p26-figure-4.png]]
*Figure 4 (WP p. 26): out-of-sample R² บน relative valuation แท่งน้ำเงินคือ placebo, beta และ characteristics 4 ตัว แท่งแดงคือ embedding 4 มิติ แท่งเขียวคือ 10 มิติ ทุกวิธีของ embedding สูงกว่า characteristics ชัดเจน*

## ผลแต่ละส่วน
บน relative valuation ผลชัดที่สุด embeddings 4 มิติอธิบายได้เกิน 50% ขณะที่ characteristics 4 ตัวได้ราว 15% และเมื่อขยายเป็น 128 มิติด้วย ridge regression ได้เกิน 70% (WP p. 4, 26)
การเพิ่ม characteristics เข้าไปช่วยได้น้อย แปลว่า embeddings มีข้อมูลส่วนใหญ่ของ characteristics อยู่แล้ว (WP p. 27)

บน return comovement ผลก้ำกึ่งกว่า market beta อธิบายได้ 2% characteristics 6 ตัวได้ 5.3% และ embeddings 10 มิติยังแพ้ characteristics (WP p. 30)
ต้องขยายมิติของ RS-L-Min จึงแซงได้ที่ 7.2% แต่การรวม embeddings กับ characteristics ดีกว่า characteristics อย่างเดียวในทุกโมเดล แปลว่า embeddings มีข้อมูลที่ characteristics ไม่มี (WP p. 30–31)

บน managed portfolio Word2Vec ได้ 26% ที่ 6 มิติ และ 29% ที่ 10 มิติ ส่วน characteristics และ recommender systems ต่ำกว่า 20% (WP p. 31–33)
PS-BERT ทำได้ดีที่สุดตั้งแต่ 35% ที่ 4 มิติไปจนเกิน 60% ที่มิติสูง (WP p. 33) ผู้เขียนให้เหตุผลว่า Word2Vec และ BERT ถูกฝึกด้วยงานเดียวกับ benchmark นี้ (WP p. 4)
ข้อที่ควรสังเกตคือกราฟของ benchmark นี้ใช้ตัวอย่างไตรมาสเดียวคือ 2022.Q4 (WP p. 32–33)

text embeddings จาก Cohere และ OpenAI ทำได้แย่ และทดสอบได้แค่ไตรมาสสุดท้ายเพราะเป็น snapshot ปัจจุบันที่มี **look-ahead bias** (ข้อมูลรู้อนาคตของช่วงที่ทดสอบ) (WP p. 24)
ตัวอย่างที่เห็นภาพคือบริษัทที่ "ใกล้" Citigroup ตาม OpenAI มี Cigna และ Caci ซึ่งแค่ชื่อขึ้นต้นคล้ายกัน (WP p. 27–29)

## ผู้เขียนสรุปอะไร และยังตอบอะไรไม่ได้
ผู้เขียนสรุปว่า embeddings จาก holdings ให้การพยากรณ์ที่แรงในงานการเงิน และแต่ละงานเหมาะกับโมเดลต่างกัน (WP p. 4, 40–42)
ส่วนการสร้าง factor จากหุ้นตัวอย่าง stress testing และการตรวจ crowded trades เป็นข้อเสนอที่ยังไม่ได้ทดสอบ (WP p. 35–38)
ผู้เขียนยอมรับว่าใช้ Word2Vec และ BERT โดยไม่มีการรับประกันทางสถิติ (WP p. 21) และ embeddings ระบุได้แค่ถึงการหมุน จึงเทียบข้ามไตรมาสตรงๆ ไม่ได้ (WP p. 39, 53)

สิ่งที่ paper ไม่ได้ตอบคือ embeddings ช่วยทำกำไรได้หรือไม่ ผู้เขียนเลือก benchmark ที่ใช้ข้อมูลไตรมาสเดียวโดยตั้งใจ และบอกว่าการทดสอบผลตอบแทนเฉลี่ยต้องใช้ข้อมูลหลายสิบปี (WP p. 18–19)
ไม่มีกลยุทธ์เทรด ไม่มีต้นทุน และไม่มีการทดสอบว่าส่วนต่างระหว่างหุ้นที่ embedding ใกล้กันจะกลับสู่ค่าเฉลี่ย

## อ่าน paper นี้ยังไงให้คุ้มเวลา
เริ่มจาก introduction (WP p. 2–5) ซึ่งสรุปผลทั้งหมดไว้แล้ว จากนั้นอ่าน section 3.1 และ 3.3 (WP p. 9–13) ที่อธิบายการเอา Word2Vec มาใช้กับพอร์ต ซึ่งตรงกับงานเรามากที่สุด
ต่อด้วย section 4 (WP p. 18–21) เพื่อเข้าใจว่า benchmark แต่ละตัววัดอะไร แล้วดู section 6.2–6.4 (WP p. 26–33) ที่เป็นผลหลัก
section 2 และ Appendix A (ทฤษฎี) กับ section 3.4 (รายละเอียด BERT) ข้ามได้ในรอบแรก ถ้าจะใช้ข้อมูลจริงให้กลับมาอ่าน Appendix D (WP p. 55–57) เรื่องการเตรียมข้อมูล

## ต่างจากงานของเราตรงไหน
| ประเด็น | paper (Gabaix et al. 2025) | PopQuants Strategy 3 และ [[H-002]] |
|---|---|---|
| ข้อมูล holdings | ระดับกองทุนจาก FactSet + hedge funds จาก 13F · ระดับกองทุนดีกว่า 13F ระดับสถาบัน (WP p. 22) | 13F ระดับผู้ยื่น ([[popquants-statistical-arbitrage-workshop-2026]] p. 65–66) |
| Word2Vec | CBOW เรียงตามน้ำหนักพอร์ต (WP p. 10, 12) | Skip-gram (`sg=1`) เรียงตาม Active Tilt (workshop p. 77–78) ซึ่งเทียบได้กับทางเลือกในเชิงอรรถ 3 ของ paper |
| baseline | placebo, beta, characteristics, PCA/recommender, text embeddings (WP p. 24 Table 1) | workshop เทียบกับ equal-weight benchmark เท่านั้น (workshop p. 97) |
| สิ่งที่วัด | valuation, comovement, การทายพอร์ต (WP p. 18–21) | ผลตอบแทนสุทธิของกลยุทธ์ pairs / vote |
| ช่วงทดสอบ | 2005.Q1–2022.Q4 รายไตรมาส (WP p. 22) | workshop: ปี 2026 ช่วงเดียว · H-002: ยังไม่ได้กำหนด |

## เครดิตและแหล่งที่มา
Gabaix, X., Koijen, R. S. J., Richmond, R. J., & Yogo, M. (2025). *Asset Embeddings*. NBER Working Paper No. 33651.
DOI: [10.3386/w33651](https://doi.org/10.3386/w33651) · basis: working paper (April 2025) · metadata ตรวจโดย `find-paper` และอ่านต้นฉบับเมื่อ 2026-11-30
· งานอื่นที่กล่าวถึง (Fama-French, Jensen et al. 2023, BERT) เราอ้างผ่าน paper นี้ · บทความนี้เขียนด้วยคำของเรา · claim ละเอียดอยู่ที่ [[gabaix-2025-asset-embeddings]]
