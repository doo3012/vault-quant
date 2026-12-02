---
type: concept
title: "การเลือกคู่ (pair selection) ใน pairs trading"
summary: "ขั้นเลือกว่าจะเทรดคู่หุ้นคู่ไหนก่อนดูสัญญาณ · คะแนนคู่มาจาก cointegration, embedding หรือ graph · แล้วต้องตัดสินว่าหุ้นตัวเดียวอยู่หลายคู่ได้หรือไม่: top-K ปล่อยให้ซ้ำ maximum weight matching ห้ามซ้ำ ซึ่ง Qureshi & Zaman พบว่าลด covariance และ turnover · อีกแนวคือเลือกเป็นกลุ่มด้วย clustering ซึ่ง Jin et al. พบว่าได้ผลใกล้กับกลุ่มตาม industry"
aliases: ["pair selection", "pairs selection", "การเลือกคู่", "การจับคู่หุ้น", "maximum weight matching", "graphical matching", "mutual top-K", "group selection", "cluster-based statistical arbitrage", "preference graph", "potential method", "market graph", "optimal path search"]
model: "claude-opus-5-5 · Gemini 4 Neon"
tags: [concept]
created: 2026-12-01
---

# การเลือกคู่ (pair selection) ใน pairs trading

## นิยาม
ขั้นก่อนการเทรดใน pairs trading ที่ตัดสินว่าจะติดตาม spread ของคู่หุ้นคู่ไหน แบ่งได้เป็นสองส่วน
(1) ให้คะแนนว่าหุ้นสองตัวควรเคลื่อนไหวด้วยกันแค่ไหน และ (2) เลือกชุดคู่จากคะแนนนั้นเป็นพอร์ต
paper แบ่ง pairs trading เป็น identification → selection ด้วย cointegration → trading ([[qureshi-2024-graphical-matching]] p. 4–5)

## ทำไมสำคัญ
เป็นเป้าหมายข้อ 2 ของ [[statarb-research]] และเป็นส่วนเดียวที่ [[H-002]] ถึง [[H-005]] ต่างกันในโปรโตคอล v1
ส่วนที่ (2) มักถูกมองข้าม: วิธีเลือกชุดคู่เปลี่ยนความเสี่ยงของพอร์ตได้แม้คะแนนคู่จะเหมือนเดิม ([[qureshi-2024-graphical-matching]] p. 2–3)

## สิ่งที่เรารู้ตอนนี้
- **คะแนนคู่แบบราคา:** regress log ราคาคู่ แล้วใช้ ADF t-statistic ของ residual เป็นคะแนน ([[qureshi-2024-graphical-matching]] p. 13)
  การกรองด้วย p-value บนคู่ทั้งหมดของ S&P 500 (ราว 125,000 คู่) ที่ p < 0.01 โดยไม่แก้ multiple testing ให้คู่ผ่านโดยบังเอิญได้ราว 1,250 คู่ ([[qureshi-2024-graphical-matching]] p. 10)
- **คะแนนคู่แบบ holdings:** cosine similarity ของ Word2Vec ที่ฝึกจากพอร์ต 13F แล้วจับคู่ด้วย mutual top-K ([[popquants-statistical-arbitrage-workshop-2026]] p. 70–72, 89)
- **หุ้นซ้ำหลายคู่:** ถ้าเลือก 250 คู่ที่ p-value ต่ำสุด หุ้นไม่กี่ตัวกินคู่ไปมาก: median 1,748 คู่ของคู่ที่ใช้หุ้นร่วมต่อเดือน เทียบ 249.5 ถ้าสุ่ม ([[qureshi-2024-graphical-matching]] p. 11–12)
  และหุ้นตัวเดียวอยู่ในคู่เฉลี่ยสูงสุด 10.2 คู่ เกิน 100 คู่ได้ ([[qureshi-2024-graphical-matching]] p. 24)
- **ผลต่อความเสี่ยง:** ในแบบจำลองของ Qureshi & Zaman สองคู่ cointegrated ที่ใช้หุ้นร่วมกันมี covariance เป็นบวก (Theorem 2) และในพอร์ต baseline ส่วนนี้คิดเป็น 50% ของ variance ([[qureshi-2024-graphical-matching]] p. 8, 12)
- **maximum weight matching:** เลือกชุดคู่ที่ผลรวมคะแนนสูงสุดโดยหุ้นแต่ละตัวอยู่ได้คู่เดียว ได้ไม่เกิน n/2 คู่ และคู่ที่คะแนนสูงสุดอาจไม่ถูกเลือกถ้าหุ้นตัวนั้นไปจับคู่อื่นแล้วผลรวมสูงกว่า ([[qureshi-2024-graphical-matching]] p. 14)
  บน S&P 500 ม.ค. 2017–พ.ค. 2023 ได้ gross Sharpe 1.23 เทียบ 0.34–0.48 ของ top-250 p-value และ turnover เป็นหนึ่งในสาม ([[qureshi-2024-graphical-matching]] p. 20, 22 · ช่วงเดียว ไม่มี out-of-sample ดู claim 15 ของ source note)
- **เลือกเป็นกลุ่มแทนคู่:** แบ่งหุ้นเป็นกลุ่มที่ไม่ทับกันด้วย clustering บน correlation แล้วเทรดหุ้นแต่ละตัวเทียบค่าเฉลี่ยกลุ่ม ([[jin-2023-correlation-clustering]] WP p. 8–9)
  baseline ที่จัดกลุ่มตาม industry FF12 ได้ Sharpe 1.08 เทียบ 0.85–1.11 ของ clustering ห้าแบบ ([[jin-2023-correlation-clustering]] WP p. 13 Table 1 · ก่อนต้นทุน ไม่มี out-of-sample) แปลว่าวิธีเลือกกลุ่มหรือคู่แบบใหม่ต้องชนะ industry ได้ก่อน (interpretation เรา)
- **ต้นทุนของการเลือกกลุ่มบ่อย:** กลยุทธ์กลุ่มของ Jin et al. ที่จัดใหม่ทุก 3 วันเหลือ Sharpe 0.28 เมื่อหักต้นทุน 0.05% ต่อครั้ง และการลดเป็นทุก 10 วันพร้อม correlation 30 วันคือจุดเริ่มของกลยุทธ์ใหม่ ([[korniejczuk-2024-graph-clustering]] p. 7–8) · ผลของกลยุทธ์ใหม่ไวต่อความถี่นี้มาก ตั้งแต่ล้มละลาย (3 วัน) ถึง 49% ต่อปี (10 วัน) (p. 19, 29 · ใช้ out-of-sample ซ้ำ)
- **รวมทุกคู่เป็นคะแนนรายหุ้น:** potential method บน preference graph หาคะแนนรายหุ้นที่อธิบายสัญญาณของทุกคู่ได้ดีที่สุด ซึ่งคือค่าเฉลี่ย z-score ของทุกคู่ที่หุ้นนั้นอยู่ แล้ว long/short 20 ตัวบนและล่าง ([[saric-2024-preference-graph]] WP p. 5–8)
  หุ้นสหรัฐ 553 ตัว 1990–2019 หลังต้นทุน 0.1% ได้ excess return 14.03% ต่อปี t = 3.94 แต่ชุดสุ่ม 50 ตัวได้ −0.54% ([[saric-2024-preference-graph]] WP p. 10 Table 2 · ไม่มี out-of-sample) · แนวคิดนี้ไม่ต้องเลือกคู่เลย
- **ประเมินคู่ผ่านหุ้นตัวที่สาม:** market graph ที่น้ำหนักเส้น = ความคล้าย DTW × ส่วนต่าง ask/bid แล้วหาเส้นทางน้ำหนักต่ำสุด ทำให้คู่ (a, b) ถูกเลือกได้จากเส้นทางอ้อม a → c → b แม้เส้นตรงไม่ผ่านเกณฑ์ ([[tatsumura-2023-market-graph]] WP p. 2–3, 6–7) · เป็นระบบ intraday ระดับ µs บนหุ้น 15 ตัว หลักฐานเรื่องกำไรอ่อน
- **อีกทางแก้หุ้นซ้ำ:** triangulation รวม vote ของทุกคู่ที่หุ้นอยู่เป็นคะแนนสุทธิต่อหุ้น แล้วเทรดเป็นรายหุ้น ([[popquants-statistical-arbitrage-workshop-2026]] p. 33–35) ต่างจาก matching ที่ห้ามซ้ำตั้งแต่เลือกคู่ (interpretation เรา)
- **คัดคู่สองขั้นเพื่อลดภาระคำนวณ:** เมื่อตลาดมีหุ้นหลักพันตัว (คู่กว่า 2.8 ล้านคู่) [[rad-2016-pairs-trading]] เรียงคู่ตาม SSD ก่อนแล้วค่อยรัน Engle–Granger หรือฟิต copula จนครบ 20 คู่ (WP p. 3, 11, 13) ซึ่งปล่อยให้หุ้นตัวเดียวอยู่หลายคู่ได้เช่นเดียวกับ top-K (p. 9)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[popquants-statistical-arbitrage-workshop-2026]] | เพิ่ม | เลือกคู่ด้วย cosine ของ Word2Vec จาก 13F + mutual top-K · triangulation รวม vote ต่อหุ้น | p. 33–35, 70–72, 89 |
| [[tatsumura-2023-market-graph]] | เพิ่ม | เลือกคู่แบบเรียลไทม์จาก market graph ด้วยเส้นทางอ้อมผ่านหุ้นตัวที่สาม · พิสูจน์ว่าระบบทำงานทัน ไม่ใช่ว่าทำกำไร | WP p. 2–7 |
| [[saric-2024-preference-graph]] | เพิ่ม | ไม่เลือกคู่ ใช้ทุกคู่แล้วรวมเป็นคะแนนรายหุ้นด้วย potential method · ผลดีขึ้นเมื่อ universe ใหญ่ขึ้น | WP p. 4–14 |
| [[korniejczuk-2024-graph-clustering]] | แย้ง (บางส่วน) | replicate กลยุทธ์กลุ่มของ Jin et al. แล้วผลหายเมื่อหักต้นทุน · กำไรของกลยุทธ์ใหม่กระจุกในหุ้นสองตัว | p. 7–8, 20–29 |
| [[jin-2023-correlation-clustering]] | เพิ่ม | เลือกเป็นกลุ่มด้วย signed clustering บน correlation · ได้ผลใกล้กับกลุ่มตาม industry FF12 · ไม่หักต้นทุน | WP p. 8–17 |
| [[qureshi-2024-graphical-matching]] | เพิ่ม | top-K ตาม p-value ทำให้หุ้นกระจุก · maximum weight matching ห้ามหุ้นซ้ำ ลด covariance และ turnover · ผลช่วงเดียวไม่มี out-of-sample | p. 8–14, 18–24 |
| [[rad-2016-pairs-trading]] | เพิ่ม | คัดคู่สองขั้น (เรียง SSD ก่อนแล้วทดสอบ Engle–Granger หรือฟิต copula จนได้ 20 คู่) ลดภาระคำนวณบนคู่หลักล้าน | WP p. 3, 9, 11, 13 |

## ข้อมูลที่ขัดกัน
ยังไม่มี

## คำถามที่ยังเปิด
- mutual top-K ในโปรโตคอล v1 ([[statarb-research]] ข้อ 5) ปล่อยให้หุ้นอยู่หลายคู่ได้ ถ้ารันแล้วหุ้นกระจุกแบบที่ Qureshi & Zaman พบ ควรเพิ่มขั้น matching ก่อนหรือหลัง top-K (ต้องตัดสินก่อน pre-register ไม่ใช่หลังเห็นผล)
- matching กับคะแนนคู่ที่ไม่ใช่ ADF (cosine ของ embedding, คะแนน graph) ยังลด covariance ได้เท่าเดิมหรือไม่ vault ยังไม่มีหลักฐาน
- ผลของ matching มาจากการกระจายหุ้น หรือจากต้นทุนที่ต่ำกว่าเพราะ turnover ต่ำ แยกกันอย่างไร
- ingest หมวด Graph-Based Pair Selection ใน `reading-list.md` ครบแล้ว · [[zhu-2026-graph-factor-statarb]] ใช้ graph ในขั้นสร้าง residual ไม่ใช่การเลือกคู่ จึงบันทึกไว้ที่ [[statistical-arbitrage]] แทน

## เกี่ยวข้องกับ
- [[statistical-arbitrage]] · [[cointegration]] · [[asset-embeddings]] · [[community-detection]]
- [[qureshi-2024-graphical-matching-explained]] · [[jin-2023-correlation-clustering-explained]]
