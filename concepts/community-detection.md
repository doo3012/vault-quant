---
type: concept
title: "Community detection (การแบ่งกลุ่มใน graph)"
summary: "การหากลุ่ม node ที่เชื่อมกันแน่นใน graph · Leiden แก้ปัญหา Louvain ที่ให้กลุ่มขาดจากกันได้และเร็วกว่า · ผลขึ้นกับ quality function, resolution γ และความสุ่ม · ใช้ใน GraphRAG และเป็นตัวเลือกให้คะแนนคู่หุ้นใน H-005"
aliases: ["community detection", "Leiden", "Louvain", "label propagation", "modularity", "CPM", "graph clustering", "การแบ่ง community", "signed clustering", "spectral clustering", "SPONGE"]
model: "claude-opus-5-5"
tags: [concept]
created: 2026-12-01
---

# Community detection (การแบ่งกลุ่มใน graph)

## นิยาม
การแบ่ง node ใน graph ออกเป็นกลุ่ม (community) ที่ภายในกลุ่มเชื่อมกันแน่นกว่าระหว่างกลุ่ม โดยทั่วไปทำด้วยการหาค่าสูงสุดของ quality function เช่น modularity หรือ CPM ([[traag-2019-leiden]] p. 1–2)

## ทำไมสำคัญ
GraphRAG ใช้ community เป็นหน่วยสรุปข้อมูล ([[edge-2024-graphrag]] p. 5–6) และ [[H-005]] มีตัวเลือกให้คะแนนคู่หุ้นจากการอยู่ community เดียวกันใน graph ผู้ยื่น–หุ้นของ 13F ส่วน [[H-004]] อาจใช้กับ graph หุ้น–หุ้นจากเอกสาร

## สิ่งที่เรารู้ตอนนี้
- modularity เทียบจำนวนเส้นจริงในกลุ่มกับจำนวนที่คาด มี resolution γ ที่ยิ่งสูงยิ่งได้กลุ่มมาก และมีปัญหา resolution limit ที่อาจรวมกลุ่มเล็กเข้ากลุ่มใหญ่ · CPM ไม่มีปัญหานี้ · การหาค่าสูงสุดเป็น NP-hard จึงใช้ heuristic ([[traag-2019-leiden]] p. 1–3)
- **Louvain** อาจให้กลุ่มที่เชื่อมกันไม่ดีหรือขาดจากกันภายใน และการรันซ้ำทำให้แย่ลง ในเครือข่ายจริงพบกลุ่มเชื่อมไม่ดีถึง 25% และขาดจากกันถึง 16% ([[traag-2019-leiden]] p. 3–4, 7 Figure 4)
- **Leiden** เพิ่มขั้น refinement จึงรับประกันว่าทุกกลุ่มเชื่อมกัน เร็วกว่า Louvain (2–20 เท่าในรอบแรกบนเครือข่ายจริง) และได้ modularity สูงกว่าทุกชุดที่ทดสอบ ([[traag-2019-leiden]] p. 4–6, 10–11 Table 1–2)
- Leiden มีความสุ่ม (ลำดับ node และการเลือกกลุ่มใน refinement ควบคุมด้วย θ) และอาจต้องรันหลายรอบกว่าจะนิ่ง (Web of Science > 750 รอบ) ([[traag-2019-leiden]] p. 5–7, 11)
- **label propagation** ถูกเลือกใน Graphiti เพราะเพิ่ม node ใหม่ทีละตัวได้ แต่กลุ่มจะเบี่ยงจากการรันใหม่ทั้งหมดและต้อง refresh เป็นระยะ ([[rasmussen-2025-zep-graphiti]] p. 4) · label propagation ก็มีรายงานว่าให้กลุ่มที่ขาดจากกันได้ ([[traag-2019-leiden]] p. 4)
- GraphRAG ใช้ Leiden แบบลำดับชั้นเพื่อสรุปข้อมูล ([[edge-2024-graphrag]] p. 5–6) ส่วน LightRAG ตัดขั้น community ออกและค้นเพื่อนบ้านหนึ่งขั้นแทน ([[guo-2025-lightrag]] p. 10748–10749)
- **signed spectral clustering:** ใช้แบ่ง graph ที่น้ำหนักติดลบได้ (เช่น correlation) ให้เส้นบวกอยู่ในกลุ่มและเส้นลบอยู่ข้ามกลุ่ม · SPONGE, Signed Laplacian และ Spectral บนค่าสัมบูรณ์ หา eigenvector K ตัวแล้วใช้ k-means++ จึงต้องกำหนด K ล่วงหน้า ต่างจาก Leiden ([[jin-2023-correlation-clustering]] WP p. 3–6)
  เลือก K ได้จาก eigenvalue ที่เกินขอบ Marchenko–Pastur หรือจำนวนที่อธิบาย variance 90% ([[jin-2023-correlation-clustering]] WP p. 10–11) แต่ถ้า window สั้น จำนวนที่ได้อาจถูกจำกัดด้วยความยาว window (claim 15 ของ source note interpretation เรา)
- กลุ่มหุ้นจาก correlation ของราคาเหมือนกลุ่ม industry FF12 ต่ำ (ARI 13.2–15.2%) แต่พอร์ต mean reversion ในกลุ่มทั้งสองแบบให้ผลตอบแทนที่ correlation กัน 0.72–0.75 และ Sharpe ใกล้กัน ([[jin-2023-correlation-clustering]] WP p. 13, 16–17 · ก่อนต้นทุน ไม่มี out-of-sample)
- สำหรับงานเลือกคู่: quality function, γ, θ, seed และจำนวนรอบ เป็น hyperparameter ทั้งหมด ต้องกำหนดบน in-sample และนับทุกชุดที่ลองเป็น trial ตามโปรโตคอล v1 ใน [[statarb-research]] (interpretation เรา)

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[traag-2019-leiden]] | เพิ่ม | นิยาม modularity/CPM · Louvain ให้กลุ่มขาดจากกันได้ · Leiden รับประกันการเชื่อมกัน เร็วกว่าและดีกว่า | p. 1–11 |
| [[edge-2024-graphrag]] | เพิ่ม | ใช้ Leiden แบบลำดับชั้นแบ่ง graph ที่ LLM สร้างเพื่อสรุปเป็นชั้น | p. 5–6 |
| [[rasmussen-2025-zep-graphiti]] | เพิ่ม | ใช้ label propagation ที่ขยายทีละ node แทน Leiden แลกกับการเบี่ยงจากการรันใหม่ | p. 4 |
| [[guo-2025-lightrag]] | เพิ่ม | ตัดขั้น community ออก ใช้เพื่อนบ้านหนึ่งขั้นแทน | p. 10748–10749 |
| [[zhu-2026-graph-factor-statarb]] | เพิ่ม | ใช้ SPONGE แบ่ง 10 กลุ่มจาก graph FADE แล้วหาร s-score ด้วย SD ระดับกลุ่ม ทำให้ Sharpe ทุก factor model เพิ่ม · partition ตรึงไว้ตลอด out-of-sample | WP p. 18 Table 6 |
| [[korniejczuk-2024-graph-clustering]] | เพิ่ม | ใช้ SPONGEsym บน correlation 30 วัน และใช้คุณสมบัติของกลุ่ม (degree ในกลุ่ม ความหนาแน่น ขนาดกลุ่ม) เป็น feature ของ classifier กรองสัญญาณ | p. 8–10 |
| [[jin-2023-correlation-clustering]] | เพิ่ม | signed spectral clustering บน correlation ของ residual return แล้วเทรด mean reversion ในกลุ่ม · ได้ผลใกล้กับกลุ่มตาม industry FF12 | WP p. 3–17 |

## ข้อมูลที่ขัดกัน
(ยังไม่มี)

## คำถามที่ยังเปิด
- graph สองฝั่ง (ผู้ยื่น–หุ้น) ควรแบ่ง community โดยตรงหรือ project เป็น graph หุ้น–หุ้นก่อน (vault ยังไม่มีเอกสารเรื่องนี้)
- community จาก holdings หรือเอกสารสอดคล้องกับ comovement ของราคาหรือไม่ (ยังไม่มีหลักฐานใน vault · [[jin-2023-correlation-clustering]] ใช้ราคาโดยตรง ไม่ได้ใช้ holdings)

## เกี่ยวข้องกับ
- [[retrieval-augmented-generation]] · [[asset-embeddings]] · [[statistical-arbitrage]]
- [[H-004]] · [[H-005]] · [[traag-2019-leiden-explained]] · [[jin-2023-correlation-clustering-explained]] · [[pair-selection]]
