---
type: paper
citekey: traag-2019-leiden
title: "From Louvain to Leiden: guaranteeing well-connected communities"
authors: ["V. A. Traag", "L. Waltman", "N. J. van Eck"]
year: 2019
journal: "Scientific Reports"
volume: 9
issue: 1
pages: "5233"
doi: "10.1038/s41598-019-41695-z"
url: "https://www.nature.com/articles/s41598-019-41695-z"
working_paper: ""
verified_against: fulltext
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "Louvain อาจให้ community ที่เชื่อมกันไม่ดีหรือขาดออกจากกัน (สูงสุด 25% และ 16% ในเครือข่ายจริง) · Leiden เพิ่มขั้น refinement รับประกันว่าทุก community เชื่อมกัน เร็วกว่าและได้ modularity สูงกว่า · ผลขึ้นกับ resolution γ และมีความสุ่ม (θ, ลำดับ node) ต้องรันหลายรอบ"
model: "claude-opus-5-5"
tags: [paper, graph, community-detection]
created: 2026-12-01
---

# From Louvain to Leiden: guaranteeing well-connected communities

> อ่านจากฉบับตีพิมพ์ใน *Scientific Reports* 9:5233 (open access CC BY 4.0) `raw/pdf/traag-2019-leiden.pdf` 12 หน้า sha256 `6d60d0f72c8e…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: fulltext** · เลขหน้าที่พิมพ์บนหน้า (1–12) = pdf page · อ่านเนื้อหาหลักครบ · Supplementary Information (pseudo-code และบทพิสูจน์) ไม่ได้อยู่ในไฟล์ ไม่ได้อ่าน
> · ตัวเลขใน Figure 4 อ่านจากภาพ ตัวเลขอื่นคัดจากเนื้อความและ Table 2

## สรุป 3 บรรทัด
- อัลกอริทึม Louvain ที่ใช้แบ่ง community กันแพร่หลายอาจให้ community ที่เชื่อมกันไม่ดีหรือขาดจากกันภายใน ในเครือข่ายจริงพบ community ที่เชื่อมไม่ดีถึง 25% และขาดจากกันถึง 16% และการรันซ้ำทำให้แย่ลง (p. 1, 7)
- Leiden เพิ่มขั้น refinement ระหว่างการย้าย node กับการรวมเครือข่าย จึงรับประกันว่าทุก community เชื่อมกันภายใน และเมื่อรันซ้ำจะลู่เข้าสู่ partition ที่ทุก subset ถูกจัดอย่างเหมาะสมเฉพาะที่ (p. 4–6 Table 1)
- บนเครือข่ายจริงหกชุด Leiden เร็วกว่า Louvain 2–20 เท่าในรอบแรกและได้ modularity สูงกว่าทุกชุด เช่น DBLP 0.8387 เทียบ 0.8262 (p. 7, 10–11 Table 2)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | modularity วัดผลต่างระหว่างจำนวนเส้นจริงใน community กับจำนวนที่คาดตาม configuration model มี resolution γ > 0 ที่ยิ่งสูงยิ่งได้ community มาก · CPM เป็น quality function อีกแบบที่ไม่มีปัญหา resolution limit · การหาค่า modularity สูงสุดเป็น NP-hard | fact | p. 1–3 สมการ 1–2 |
| 2 | Louvain มีสองขั้น: ย้าย node ทีละตัวไปยัง community ที่เพิ่ม quality มากที่สุด แล้วรวมแต่ละ community เป็น node ของเครือข่ายใหม่ ทำซ้ำจน quality ไม่เพิ่ม | fact | p. 2 Figure 1 |
| 3 | Louvain อาจให้ community ที่ขาดจากกันภายใน เมื่อ node ที่เป็นสะพานถูกย้ายออก node ที่เหลือยังอยู่ใน community เดิมได้ และหลังรวมเครือข่ายแล้วแยกไม่ได้อีก · การรันซ้ำเพิ่ม quality แต่ทำให้ปัญหานี้แย่ลง | fact / interpretation (ของผู้เขียน) | p. 3–4 Figure 2 |
| 4 | ปัญหานี้ต่างจาก resolution limit ของ modularity และเกิดแม้ใช้ CPM · เคยมีรายงานว่า label propagation ก็ให้ community ที่ขาดจากกันได้ | fact | p. 3–4 |
| 5 | Leiden มีสามขั้น: ย้าย node แบบ fast local move (ไปดูเฉพาะ node ที่เพื่อนบ้านเปลี่ยน) → refinement แยก community เป็นกลุ่มย่อยที่เชื่อมกันดี → รวมเครือข่ายตาม partition ที่ refine แล้ว โดยใช้ partition ก่อน refine เป็นค่าตั้งต้น | fact | p. 4–6 Figure 3 |
| 6 | ใน refinement การรวม node เลือก community แบบสุ่ม ยิ่ง quality เพิ่มมากยิ่งมีโอกาสถูกเลือก ความสุ่มกำหนดด้วย θ · การทดลองใช้ θ = 0.01 และผู้เขียนระบุว่าช่วงราว 0.0005–0.1 ให้ผลสมเหตุสมผล · ลำดับ node ในคิวเริ่มต้นก็สุ่ม | fact | p. 5–7 |
| 7 | การรับประกัน (Table 1): ทุกรอบ Leiden ให้ community ที่ γ-separated และ γ-connected (Louvain ไม่รับประกัน connected) · หลังรอบที่ partition ไม่เปลี่ยน ทุก node อยู่ในตำแหน่งที่ดีที่สุดเฉพาะที่ · เมื่อรันต่อไปจะลู่เข้าสู่ subset optimality | fact | p. 6 Table 1 |
| 8 | Figure 4: Louvain รอบแรกให้ community เชื่อมไม่ดีเฉลี่ย 23% (Amazon), 16% (DBLP), 14% (Web UK) · หลังรอบที่ 2 community ที่ขาดจากกันเพิ่มขึ้นมาก DBLP ถึง 16% · หลังสี่รอบ Amazon ขาดจากกัน 5% แต่เชื่อมไม่ดี 25% | fact | p. 7 Figure 4 |
| 9 | Leiden รอบแรกมี community เชื่อมไม่ดีมากกว่า Louvain แต่ลดลงทุกรอบ และดีกว่า Louvain ตั้งแต่รอบที่ 2 | fact | p. 8 Figure 4 |
| 10 | ความเร็ว: บนเครือข่ายจำลอง Leiden เร็วกว่า 10–100 เท่าในเครือข่ายใหญ่ที่แบ่งยาก (μ = 0.9, n = 10⁷: Louvain เกือบ 2.5 วัน Leiden ไม่ถึง 10 นาที) · บนเครือข่ายจริงรอบแรกเร็วกว่า 1.6–20 เท่า | fact | p. 9–11 Figure 7–8 |
| 11 | Table 2 modularity สูงสุดจาก 10 การทำซ้ำ × 10 รอบ (Louvain / Leiden): DBLP 0.8262 / 0.8387 · Amazon 0.9301 / 0.9341 · IMDB 0.7062 / 0.7069 · Live Journal 0.7653 / 0.7739 · Web of Science 0.7911 / 0.7951 · Web UK 0.9796 / 0.9801 | fact | p. 7 Table 2 |
| 12 | การไปถึงรอบที่ partition ไม่เปลี่ยนอาจใช้หลายรอบ: DBLP เกือบ 80 รอบ Web of Science มากกว่า 750 รอบ | fact | p. 11 Figure 10 |
| 13 | ผู้เขียนสรุปว่าควรใช้ Leiden แทน Louvain เสมอ · ผู้เขียนเป็นที่ปรึกษาให้ CWTS B.V. ซึ่งใช้ community detection ในผลิตภัณฑ์เชิงพาณิชย์ | interpretation (ของผู้เขียน) / fact | p. 11, 12 |
| 14 | ถ้าใช้ community เลือกคู่หุ้น (H-005) ผลขึ้นกับ quality function (modularity หรือ CPM), γ, θ, seed และจำนวนรอบ ซึ่งทั้งหมดต้องกำหนดล่วงหน้าบน in-sample และนับทุกชุดที่ลองเป็น trial · และความสุ่มทำให้ต้องรันหลาย seed หรือกำหนด seed ตายตัวใน pre-registration | interpretation (ของเรา) | p. 1–2, 5–7 |
| 15 | paper ไม่ได้พูดถึง community แบบลำดับชั้นที่ [[edge-2024-graphrag]] ใช้ (p. 5–6 ของ Edge) และไม่ได้พูดถึงการทำงานกับ graph สองฝั่งอย่างผู้ยื่น–หุ้นของ 13F · ทดสอบเฉพาะเครือข่ายจริงหกชุดและเครือข่ายจำลอง ไม่มีข้อมูลการเงิน | interpretation (ของเรา) | p. 7 Table 2 |

เลขหน้า: เลขที่พิมพ์บนหน้า = pdf page (บทความเลขที่ 5233)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** เครือข่ายจริง 6 ชุด DBLP, Amazon, IMDB, Live Journal, Web of Science, Web UK (3 แสนถึง 39 ล้าน node) และเครือข่ายจำลองที่ community ขนาด 50 node ดีกรีเฉลี่ย 10 สัดส่วนเส้นข้าม community μ (p. 7, 9 Table 2)
- **การตั้งค่า:** modularity γ = 1 สำหรับเครือข่ายจริง · CPM สำหรับเครือข่ายจำลอง · θ = 0.01 · ทำซ้ำ 10 ครั้ง (p. 7, 9)
- **โค้ด:** Java (`networkanalysis`) และ Python (`leidenalg`) เผยแพร่บน GitHub และ Zenodo (p. 7)
- ไม่เกี่ยวกับการเงิน ไม่มีราคา ไม่มี signal เทรด

## ใช้กับงานเราอย่างไร
- เป็นต้นฉบับของอัลกอริทึมที่ [[edge-2024-graphrag]] ใช้แบ่ง community และเป็นตัวเลือก "community ร่วม" ของ [[H-005]] ในโปรเจกต์ [[statarb-research]] ดูหน้า [[community-detection]]
- ยืนยันว่าถ้าจะใช้ community ควรใช้ Leiden ไม่ใช่ Louvain เพราะ Louvain ให้กลุ่มที่ขาดจากกันได้ ซึ่งจะทำให้สองหุ้นที่ไม่เกี่ยวกันถูกนับว่าอยู่กลุ่มเดียวกัน (interpretation ของเรา จาก p. 3, 8)
- [[rasmussen-2025-zep-graphiti]] เลือก label propagation แทน Leiden เพื่อขยายทีละ node (p. 4 ของ Zep) แต่ paper นี้ระบุว่า label propagation ก็ให้ community ที่ขาดจากกันได้ (p. 4) อีกเหตุผลที่ H-005 ควรรัน Leiden ใหม่ทั้งหมดทุกงวด (interpretation ของเรา)
- ต่างจากงานเรา: paper วัดคุณภาพด้วย modularity และความเชื่อมกันของกลุ่ม ไม่ได้วัดว่ากลุ่มมีความหมายกับงานภายนอก · งานเราต้องวัดว่าคู่ในกลุ่มเดียวกันทำผลตอบแทนได้หรือไม่

## Open questions
- graph ผู้ยื่น–หุ้นเป็น graph สองฝั่ง ควรแบ่ง community บน graph สองฝั่งโดยตรง หรือ project เป็น graph หุ้น–หุ้นก่อน (paper ไม่ได้ครอบคลุม ต้องหาเอกสารเพิ่ม)
- ควรใช้ modularity หรือ CPM และ γ เท่าไร สำหรับเครือข่ายหุ้นที่ต้องการกลุ่มขนาดพอเหมาะกับการเลือกคู่
- ผลการแบ่งเปลี่ยนตาม seed มากแค่ไหนบนข้อมูล 13F (ต้องวัดเองใน in-sample)

## เกี่ยวข้องกับ
- concept: [[community-detection]] · [[retrieval-augmented-generation]]
- บทความ: [[traag-2019-leiden-explained]]
- paper: [[edge-2024-graphrag]] (ใช้ Leiden) · [[rasmussen-2025-zep-graphiti]] (ใช้ label propagation แทน) · [[guo-2025-lightrag]] (ตัดขั้น community)
- hypothesis: [[H-005]] · [[H-004]]
