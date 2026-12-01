---
type: article
title: "RAG หรือ GraphRAG? การเทียบแบบคุมเงื่อนไขที่พบว่าไม่มีฝ่ายชนะตลอด (Han และคณะ 2026)"
about: ["[[han-2026-rag-vs-graphrag]]"]
basis: working_paper
read_min: 12
status: draft
summary: "บทความอ่านเข้าใจ: เทียบ RAG กับ GraphRAG สี่แบบภายใต้ setting เดียวกัน ผลที่แต่ละฝ่ายชนะคนละงาน ต้นทุนของ graph และ position bias ของ LLM-as-a-judge ที่ทำให้ต้องอ่านผลของ Edge et al. อย่างระวัง"
model: "claude-opus-5-5"
tags: [article, rag, knowledge-graph, benchmark]
created: 2026-12-01
---

# RAG หรือ GraphRAG? (Han และคณะ 2026)

## สรุปสั้นก่อนอ่าน
ถ้าคุณอ่าน [[edge-2024-graphrag-explained]] มาแล้ว จะเห็นว่า GraphRAG ชนะ vector RAG ชัดเจน paper นี้ถามว่าผลนั้นยังจริงไหมเมื่อคุมเงื่อนไขให้เท่ากันและวัดกับคำตอบที่คนเขียน
คำตอบคือไม่มีฝ่ายชนะตลอด RAG ดีกว่าในคำถามข้อเท็จจริงที่ต้องการรายละเอียด GraphRAG ดีกว่าในคำถามที่ต้องเชื่อมหลายข้อเท็จจริง (p. 2, 4)
และการให้ LLM ตัดสินผลมีความลำเอียงตามลำดับที่แสดงคำตอบ จนผลกลับข้างได้ (p. 7)

> basis: arXiv v4 (7 Nov 2026) ในรูปแบบ KDD '26 ฉบับตีพิมพ์คือ KDD '26 pp. 8966–8977 ซึ่งเราไม่ได้อ่าน · ไฟล์ไม่มีเลขหน้าพิมพ์ เลขหน้าในวงเล็บคือลำดับหน้า PDF

## โจทย์มาจากไหน
ห่าวอวี่ ฮั่น (Haoyu Han) และคณะจาก Michigan State University, University of Oregon, Meta และ IBM ชี้ว่างาน GraphRAG ที่ผ่านมาแต่ละชิ้นใช้ชุดข้อมูล วิธีสร้าง graph และวิธีประเมินของตัวเอง
จึงสรุปได้ยากว่า graph ช่วยเมื่อไรและทำให้แย่เมื่อไร (p. 1–2)
paper นี้จึงสร้าง benchmark ที่คุมทุกอย่างให้เหมือนกัน ยกเว้นวิธีดึงข้อมูล

## ผู้เขียนทดสอบอะไร
ฝั่ง RAG คือ RAG มาตรฐานที่แบ่งเอกสารเป็น chunk แปลงเป็นเวกเตอร์ แล้วดึง chunk ที่ใกล้ query ที่สุด (p. 3) ฝั่ง GraphRAG แบ่งเป็นสี่กลุ่ม (p. 3)
**KG-based** สร้าง knowledge graph แล้วดึงความสัมพันธ์รอบ entity ที่ตรงกับคำถาม
**community-based** คือ GraphRAG ของ Edge et al. ทั้งแบบ Local (ดึง entity และ community ระดับล่าง) และ Global (ดึงสรุป community ระดับบน)
**HippoRAG2** ใช้ graph ช่วยเลือก chunk ข้อความเดิม และ **RAPTOR** สร้างสรุปเป็นชั้นโดยไม่ต้องมี knowledge graph

ทุกวิธีใช้ chunk ราว 256 token, embedding ตัวเดียวกัน, ดึง 10 อันดับแรก, สร้าง graph ด้วย GPT-4o-mini และใช้ Llama-3.1 ขนาด 8B และ 70B สร้างคำตอบ (p. 3)
ผู้เขียนแยกขั้นดึงข้อมูลออกจากขั้นสร้างคำตอบ เพื่อให้ความต่างมาจากการดึงข้อมูลเท่านั้น (p. 3)

## ผลด้านการตอบคำถาม
```mermaid
xychart-beta
  title "NQ (ขั้นเดียว, F1) และ MultiHop-RAG (หลายขั้น, accuracy) (Table 1–2, p. 4)"
  x-axis ["RAG", "RAPTOR", "KG triplets", "KG +text", "Comm. Local", "Comm. Global", "HippoRAG2"]
  y-axis "%" 30 --> 75
  bar [64.78, 60.04, 34.28, 50.27, 63.01, 54.48, 61.03]
  bar [67.02, 68.78, 41.24, 48.51, 69.01, 64.40, 70.27]
```
*แท่งแรกของแต่ละวิธีคือ NQ แท่งที่สองคือ MultiHop-RAG · RAG ดีที่สุดบน NQ ส่วน HippoRAG2 ดีที่สุดบน MultiHop-RAG · KG-based ที่ดึงแค่ความสัมพันธ์แย่ที่สุดทั้งสองงาน*

บน NQ ซึ่งเป็นคำถามขั้นเดียว RAG ได้ F1 สูงสุดที่ 64.78 แต่บนคำถามหลายขั้น HippoRAG2 และ community-based แบบ Local นำ (p. 4 Table 1–2)
GraphRAG แบบ Global ซึ่งชนะใน paper ของ Edge et al. ทำได้แย่บนคำถามที่ต้องการรายละเอียด และบนคำถามที่ควรตอบว่า "ข้อมูลไม่พอ" ได้เพียง 19.27% เทียบกับ RAG ที่ 96.01% ผู้เขียนมองว่าเป็นสัญญาณของการตอบแบบแต่งขึ้น (p. 4 Table 2)
KG-based แย่เพราะ graph ที่สร้างได้ไม่ครบ มีเพียงราว 65.8% ของ entity ที่เป็นคำตอบอยู่ใน graph ของ HotpotQA (p. 4, 11)

สองวิธีถูกคนละข้อกันพอสมควร บน MultiHop-RAG คำถาม 13.6% ตอบถูกเฉพาะ GraphRAG และ 11.6% ตอบถูกเฉพาะ RAG (p. 5)
ผู้เขียนจึงลองสองวิธีผสม **Selection** ให้ LLM ดูคำถามแล้วเลือกวิธีเดียว และ **Integration** ดึงจากทั้งสองแล้วรวม context
บน MultiHop-RAG กับ Llama 70B ดีกว่า baseline ที่ดีที่สุด 1.1% และ 6.4% ตามลำดับ (p. 5–6) แต่ในงาน summarization Integration ได้ใกล้เคียง RAG อย่างเดียว (p. 7)

## ต้นทุนและคุณภาพของ graph
GraphRAG ไม่ได้มาฟรี บน MultiHop-RAG การสร้าง index ของ RAG ใช้ 135 วินาที ขณะที่ KG-based ใช้ 7,702 และ community-based ใช้ 5,560 วินาที (p. 6 Table 4)
คุณภาพยังขึ้นกับ LLM ที่ใช้สร้าง graph เปลี่ยนจาก GPT-4o-mini เป็น GPT-4o แล้วความแม่นรวมขึ้นจาก 71.17 เป็น 75.08 (p. 6 Table 5)

## position bias ของ LLM-as-a-judge
![[assets/han-2026-rag-vs-graphrag/p08-figure-4.png]]
*Figure 4 (p. 8): สัดส่วนที่ LLM ตัดสินให้แต่ละฝ่ายชนะ เมื่อแสดง RAG ก่อน (Order 1, แท่งทึบ) และแสดง GraphRAG ก่อน (Order 2, แท่งลาย) · เพียงสลับลำดับ ผลด้าน comprehensiveness ของ RAG กับ GraphRAG Local กลับข้างได้เกือบทั้งหมด*

ส่วนนี้สำคัญต่อการอ่าน paper ของ Edge et al. ผู้เขียนให้ LLM ตัดสินแบบเดียวกับ Edge et al. แต่สลับลำดับคำตอบ และพบว่าผลเปลี่ยนมาก บางกรณีกลับข้าง (p. 7)
GPT-4o ไวต่อลำดับมาก ส่วน GPT-5.4 ลดความลำเอียงได้แต่ไม่หมด (p. 7, 12)
เมื่อเฉลี่ยสองลำดับ ข้อสรุปที่ยังอยู่คือ GraphRAG แบบ Global ให้คำตอบหลากหลายกว่า ส่วน RAG ครอบคลุมรายละเอียดกว่า (p. 12)
ผู้เขียนแนะนำให้ประเมินทั้งสองลำดับแล้วรายงานค่าเฉลี่ย และใช้ judge หลายตัวถ้าทำได้ (p. 12)

## ผู้เขียนสรุปอะไร และยังตอบอะไรไม่ได้
ผู้เขียนสรุปว่าไม่ควรมอง RAG กับ GraphRAG เป็นทางเลือกที่ต้องเลือกอย่างใดอย่างหนึ่ง ระบบรุ่นต่อไปควรสร้าง graph ได้น่าเชื่อถือขึ้นและปรับการดึงข้อมูลตามชนิดคำถาม (p. 9)
paper ยังไม่ได้ตอบว่าควรแบ่งชนิดคำถามอย่างไรให้แม่นกว่าการถาม LLM และใช้ LLM สร้าง graph รุ่นเดียวในงานหลัก (ผลของ GPT-4o อยู่ในภาคผนวก)

## อ่าน paper นี้ยังไงให้คุ้มเวลา
paper สั้น 12 หน้า อ่าน introduction (p. 1–2) ที่สรุปข้อค้นพบไว้ครบ แล้วดู section 3 (p. 3) เพื่อเข้าใจสี่กลุ่มของ GraphRAG
จากนั้นอ่าน section 4.2 และ 4.4–4.7 (p. 4–6) คู่กับ Table 1–2 และ 4–5 · ถ้าคุณจะใช้ LLM ตัดสินผลงานของตัวเอง อ่าน section 5.3 (p. 7) และภาคผนวกเรื่อง position bias (p. 12)

## ต่างจากงานของเราตรงไหน
| ประเด็น | paper (Han et al. 2026) | งานใน vault ([[H-004]], [[H-003]]) |
|---|---|---|
| ข้อมูล | ข้อความ (Wikipedia, ข่าว, นิยาย, การประชุม) (p. 3–7) | holdings 13F |
| ตัวที่เปรียบเทียบ | RAG กับ GraphRAG สี่แบบ (p. 3) | Word2Vec, hybrid, วิธีแบบ graph เทียบ baseline ตามโปรโตคอล v1 |
| การวัดผล | F1, accuracy, ROUGE, BERTScore และ LLM ตัดสินแบบสลับลำดับ (p. 4–7) | ผลตอบแทนสุทธิ out-of-sample ไม่ใช้ LLM ตัดสิน |
| การผสมสองวิธี | Selection / Integration ช่วยในงาน QA ไม่ช่วยใน summarization (p. 5–7) | วิธี hybrid ใน H-003 ยังไม่มีหลักฐานกับการเลือกคู่ |
| ผลของ LLM ที่ใช้สร้าง graph | GPT-4o ดีกว่า GPT-4o-mini (p. 6) | ถ้า H-004 ใช้ LLM รุ่นของ LLM เป็นตัวแปรที่ต้องกำหนดล่วงหน้าและนับเป็น trial |

## เครดิตและแหล่งที่มา
Han, H., Ma, L., Wang, Y., Shomer, H., Guo, K., Lei, Y., Qi, Z., Hua, Z., Long, B., Liu, H., Aggarwal, C., & Tang, J. (2026). *RAG vs. GraphRAG: A Systematic Evaluation and Key Insights*. In Proceedings of KDD '26, 8966–8977.
DOI: [10.1145/3770855.3817575](https://doi.org/10.1145/3770855.3817575) · basis: working paper (arXiv:2502.11371v4) · metadata ตรวจโดย `find-paper` และอ่านต้นฉบับเมื่อ 2026-12-01
· ระบบและชุดข้อมูลที่กล่าวถึง (HippoRAG2, RAPTOR, NQ, HotpotQA, MultiHop-RAG) เราอ้างผ่าน paper นี้ · บทความนี้เขียนด้วยคำของเรา · claim ละเอียดอยู่ที่ [[han-2026-rag-vs-graphrag]]
