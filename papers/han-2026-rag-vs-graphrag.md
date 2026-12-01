---
type: paper
citekey: han-2026-rag-vs-graphrag
title: "RAG vs. GraphRAG: A Systematic Evaluation and Key Insights"
authors: ["Haoyu Han", "Li Ma", "Yu Wang", "Harry Shomer", "Kai Guo", "Yongjia Lei", "Zhisheng Qi", "Zhigang Hua", "Bo Long", "Hui Liu", "Charu C. Aggarwal", "Jiliang Tang"]
year: 2026
journal: "Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 (KDD '26)"
pages: "8966-8977"
doi: "10.1145/3770855.3817575"
url: "https://doi.org/10.1145/3770855.3817575"
working_paper: "arXiv:2502.11371v4 (7 Nov 2026) · รูปแบบ KDD '26 ไม่มีเลขหน้าพิมพ์"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "เทียบ RAG กับ GraphRAG 4 แบบภายใต้ setting เดียวกัน · ไม่มีฝ่ายไหนชนะตลอด: RAG ดีกว่าในคำถามข้อเท็จจริงเชิงรายละเอียด GraphRAG ดีกว่าในคำถามหลายขั้น · LLM-as-a-judge มี position bias ที่ทำให้ผลกลับข้างได้ ซึ่งแย้งกับวิธีประเมินของ Edge et al."
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, benchmark]
created: 2026-12-01
---

# RAG vs. GraphRAG: A Systematic Evaluation and Key Insights

> อ่านจากฉบับ arXiv v4 (7 Nov 2026) ในรูปแบบ KDD '26 `raw/pdf/han-2026-rag-vs-graphrag-wp.pdf` 12 หน้า sha256 `e9bc7516f9ca…` · metadata ตรวจโดย `find-paper` แล้ว (หน้า ACM ปฏิเสธการเข้าถึง)
> · **basis: working paper** ฉบับตีพิมพ์คือ KDD '26 pp. 8966–8977 ซึ่งเราไม่ได้อ่าน ตัวเลขอาจต่างกัน
> · **ไฟล์ไม่มีเลขหน้าพิมพ์** เลขหน้าที่อ้างจึงเป็นลำดับหน้า PDF (p. N = pdf page N)
> · ตัวเลขคัดจาก Table 1–5 และเนื้อความ ตรวจกับประโยคบรรยายรอบข้างแล้ว

## สรุป 3 บรรทัด
- ผู้เขียนเทียบ RAG แบบ dense กับ GraphRAG สี่กลุ่ม (KG-based, community-based แบบของ Edge et al., HippoRAG2, RAPTOR) โดยคุม chunk, embedding, จำนวนที่ดึง และ LLM ที่ใช้ตอบให้เหมือนกัน (p. 2–3)
- ไม่มีฝ่ายชนะตลอด: บน NQ (คำถามขั้นเดียว) RAG ได้ F1 64.78 สูงสุด แต่บน MultiHop-RAG HippoRAG2 ได้ 70.27 เทียบกับ RAG 67.02 (p. 4 Table 1–2)
- เมื่อประเมินกับคำตอบอ้างอิงที่คนเขียน GraphRAG แบบ global แพ้ RAG และการให้ LLM ตัดสินมี position bias ที่ทำให้ผลกลับข้างได้ ซึ่งขัดกับผลของ Edge et al. (p. 7)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | setting ที่คุมให้เหมือนกัน: สร้าง graph ด้วย GPT-4o-mini · chunk ราว 256 token · embedding ด้วย text-embedding-ada-002 · ดึง top-10 · LLM ที่ใช้ตอบคือ Llama-3.1-8B และ 70B | fact | p. 3 |
| 2 | NQ (คำถามขั้นเดียว) F1: RAG 64.78 · Community-GraphRAG (Local) 63.01 · HippoRAG2 61.03 · KG-GraphRAG (Triplets only) 34.28 | fact | p. 4 Table 1 |
| 3 | HotpotQA (หลายขั้น) F1: HippoRAG2 63.01 · Community-GraphRAG (Local) 61.66 · RAG 60.04 | fact | p. 4 Table 1 |
| 4 | MultiHop-RAG accuracy รวม: HippoRAG2 70.27 · Community (Local) 69.01 · RAG 67.02 · Community (Global) 64.40 · ในคำถามที่ควรตอบว่า "ข้อมูลไม่พอ" Community (Global) ได้ 19.27 เทียบกับ RAG 96.01 ผู้เขียนตีความว่าเสี่ยง hallucination | fact | p. 4 Table 2 |
| 5 | graph ที่สร้างได้ไม่ครบ: มีเพียงราว 65.8% ของ entity ที่เป็นคำตอบอยู่ใน KG ของ HotpotQA และ 65.5% ของ NQ | fact | p. 4, 11 |
| 6 | สองวิธีเสริมกัน: บน MultiHop-RAG คำถาม 13.6% ตอบถูกเฉพาะ GraphRAG และ 11.6% ตอบถูกเฉพาะ RAG | fact | p. 5 Figure 2 |
| 7 | Selection (ให้ LLM จัดประเภทคำถามแล้วส่งไปวิธีเดียว) และ Integration (ดึงทั้งสองแล้วต่อ context) บน MultiHop-RAG กับ Llama 70B ดีกว่า baseline ที่ดีที่สุด 1.1% และ 6.4% · แต่ใน summarization Integration ได้ใกล้เคียง RAG อย่างเดียว | fact | p. 5–7 |
| 8 | ต้นทุนบน MultiHop-RAG: เวลาสร้าง RAG 135 วินาที · KG-GraphRAG 7,702 · Community 5,560 · เวลาดึง RAG 1,724 · KG 14,434 · Community 1,249 · พื้นที่ 127MB / 117MB / 165MB | fact | p. 6 Table 4 |
| 9 | LLM ที่ใช้สร้าง graph มีผล: MultiHop-RAG (Llama 70B) RAG 65.77 · graph จาก GPT-4o-mini 71.17 · graph จาก GPT-4o 75.08 | fact | p. 6 Table 5 |
| 10 | summarization ที่วัดกับคำตอบอ้างอิงของคน (ROUGE-2, BERTScore): RAG, RAPTOR และ HippoRAG2 ทำได้ดี Community (Global) ทำได้แย่กว่า ซึ่งขัดกับ Edge et al. ที่ Global ชนะ | fact | p. 7 Table 6–7 |
| 11 | position bias: เมื่อสลับลำดับคำตอบที่ให้ LLM ตัดสิน ผลเปลี่ยนมากและบางกรณีกลับข้าง · GPT-4o ไวต่อลำดับมาก · GPT-5.4 ลด bias ได้แต่ไม่หมด | fact | p. 7, 12 |
| 12 | Community-GraphRAG ดึง context มากกว่า RAG (9,770 เทียบ 3,631 token บน MultiHop-RAG) · เมื่อเพิ่ม token ให้ RAG เท่ากัน ผลดีขึ้นแต่ข้อสรุปหลักไม่เปลี่ยน | fact | p. 11–12 |
| 13 | ผู้เขียนสรุปว่า RAG กับ GraphRAG เสริมกัน ไม่มีฝ่ายชนะตลอด และ GraphRAG มีต้นทุนทั้งการสร้าง เวลา พื้นที่ และขึ้นกับคุณภาพการสร้าง graph · แนะนำให้ประเมินทั้งสองลำดับแล้วเฉลี่ย | interpretation (ของผู้เขียน) | p. 2, 9, 12 |
| 14 | ผลของ Edge et al. ที่ GraphRAG ชนะ vector RAG น่าจะขึ้นกับทั้งชนิดคำถาม (ระดับทั้งคลัง) และการประเมินด้วย LLM ที่ไม่มีคำตอบอ้างอิง · Edge et al. บอกว่ารันซ้ำหลายรอบแต่ไม่ได้ระบุว่าสลับลำดับคำตอบ | interpretation (ของเรา) | p. 7 · [[edge-2024-graphrag]] p. 8 |
| 15 | บทเรียนต่องานเรา: วิธีประเมินเปลี่ยนข้อสรุปได้ จึงควรวัด [[H-004]] ด้วยผลตอบแทนตามโปรโตคอล v1 ไม่ใช่ด้วย LLM ตัดสิน · และถ้าใช้ LLM สร้าง graph รุ่นของ LLM เป็นตัวแปรที่เปลี่ยนผล ต้องกำหนดล่วงหน้าและนับเป็น trial | interpretation (ของเรา) | p. 6–7 |

เลขหน้า: ไฟล์ไม่พิมพ์เลขหน้า ใช้ pdf page

## วิธีการ (data, universe, period, signal)
- **QA:** NQ (ขั้นเดียว) · HotpotQA และ MultiHop-RAG (หลายขั้น) · NovelQA (21 ประเภทคำถาม) วัดด้วย P/R/F1 หรือ accuracy (p. 3–4)
- **Summarization:** SQuALITY, QMSum (เอกสารเดียว) · ODSum-story, ODSum-meeting (หลายเอกสาร) วัดด้วย ROUGE-2 และ BERTScore เทียบกับคำตอบที่คนเขียน (p. 7)
- **เพิ่มเติม:** LongBench-v2 และ LoCoMo · วิเคราะห์ token, เวลา และพื้นที่ (p. 8–9)
- **reranking และ iterative retrieval:** bge-reranker-large และ IRCoT ช่วยทุกวิธี แต่ข้อสรุปหลักไม่เปลี่ยน (p. 3–4)
- ไม่ใช่งานการเงิน

## ใช้กับงานเราอย่างไร
- แย้งบางส่วนกับ [[edge-2024-graphrag]] และทำให้ข้อสรุปในหน้า [[retrieval-augmented-generation]] ระวังขึ้น: GraphRAG ไม่ได้ดีกว่า RAG ทั่วไป ขึ้นกับชนิดคำถามและวิธีประเมิน
- สำหรับ [[H-004]]: ถ้าใช้ LLM สร้าง graph คุณภาพ graph ขึ้นกับรุ่นของ LLM (claim 9) และ graph ไม่ครบราวหนึ่งในสาม (claim 5)
- แนวคิด Selection / Integration คล้ายวิธี hybrid ใน [[H-003]] (รวมหลักฐานจากหลายวิธี) แต่ Integration ไม่ได้ช่วยทุกงาน (claim 7)
- ต่างจากงานเรา: วัดคุณภาพคำตอบของ LLM ไม่ได้วัดผลตอบแทน และข้อมูลเป็นข้อความ ไม่ใช่ holdings

## Open questions
- ตัวเลขในฉบับ KDD ต่างจาก arXiv v4 หรือไม่
- ผลบน NovelQA แยกตามประเภทคำถาม (Table 3) ยังไม่ได้ตรวจละเอียดทุกช่อง
- คำถามแบบ "หุ้นไหนเกี่ยวข้องกับหุ้นนี้" ใกล้กับคำถามขั้นเดียวหรือหลายขั้นมากกว่า ถ้าใกล้ขั้นเดียว ผลของ paper นี้ชี้ว่า RAG แบบธรรมดาอาจพอ (interpretation เรา)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]]
- บทความ: [[han-2026-rag-vs-graphrag-explained]]
- paper: [[edge-2024-graphrag]]
- hypothesis: [[H-004]]
