---
type: paper
citekey: barry-2025-graphrag-finance
title: "GraphRAG: Leveraging Graph-Based Efficiency to Minimize Hallucinations in LLM-Driven RAG for Finance Data"
authors: ["Mariam Barry", "Gaëtan Caillaut", "Pierre Halftermeyer", "Raheel Qader", "Mehdi Mouayad", "Dimitri Cariolaro", "Fabrice Le Deit", "Joseph Gesnouin"]
year: 2025
journal: ""
doi: ""
url: "https://hal.science/hal-04907346v1"
working_paper: "HAL hal-04907346v1 (ฝาก 22 Jan 2025) · หน้าปก HAL ระบุว่านำเสนอใน workshop Knowledge Graph & GenAI ของ COLING 2025 (Abu Dhabi, Jan 2025) · ไม่มี DOI"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "BNP Paribas, Lingua Custodia และ Neo4j ทดสอบ RAG แบบ graph บน FinanceBench (150 คำถาม): แปลง chunk เป็น fact ด้วย LLM ทำให้ faithfulness สูงขึ้น 0.016–0.093 และใช้ token น้อยลงมาก · แต่วัดแค่ความสอดคล้องกับ context ไม่ได้วัดความถูกต้องของคำตอบ · ตัวเลข '6%' และ '734 เท่า' ใน abstract ตรวจกับตารางไม่ได้ตรงๆ"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, finance]
created: 2026-12-01
---

# GraphRAG: Leveraging Graph-Based Efficiency to Minimize Hallucinations in LLM-Driven RAG for Finance Data

> อ่านจากฉบับ HAL (hal-04907346v1, 22 Jan 2025) `raw/pdf/barry-2025-graphrag-finance-wp.pdf` 13 หน้า sha256 `1c0e95f3ac93…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** ฉบับฝาก HAL ไม่รู้ว่าตรงกับฉบับใน proceedings ของ workshop หรือไม่ ตัวเลขอาจต่างกัน
> · **ไม่มีเลขหน้าพิมพ์** pdf page 1 เป็นปกของ HAL เนื้อหาเริ่ม pdf page 2 · เลขหน้าที่อ้างจึงเป็น pdf page
> · อ่านครบทุกหน้า · Figure 4 (จำนวน token) ไม่มีตัวเลขในข้อความ อ่านค่าโดยประมาณจากภาพ

## สรุป 3 บรรทัด
- ทดสอบ RAG สามแบบบน FinanceBench (150 คำถาม 84 เอกสาร filing): Text RAG ปกติ · Facts RAG ที่ให้ LLM แปลง chunk เป็นประโยค fact สั้นๆ · KG-RAG ที่ใช้ graph จากเครื่องมือของ Neo4j (pdf p. 4–6)
- Facts RAG มี faithfulness สูงกว่า Text RAG ทุกโมเดล (+0.093, +0.048, +0.016 สำหรับ 3B, 8B, 32B) และใช้ token ตอนตอบน้อยกว่ามาก แต่ตัววัด hallucination ของ Qwen 32B แย่ลงจาก 0.395 เป็น 0.594 (pdf p. 7 Table 1, Figure 4)
- งานเปรียบเทียบเอกสารกฎหมาย DORA กับ FFIEC: จับกลุ่ม chunk ด้วย KNN (k = 10) ลด API call จาก 1,975,944 เหลือ 2,690 และพบข้อขัดกันที่เป็นไปได้ 8 จุด โดยไม่ได้ตรวจว่าถูกหรือไม่ (pdf p. 8)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ผู้เขียนมาจาก BNP Paribas, Lingua Custodia, Neo4j และบริษัทที่ปรึกษาด้าน graph · ใช้ทรัพยากรคำนวณของ Lingua Custodia และ BNP Paribas | fact | pdf p. 2, 9 |
| 2 | Text RAG: chunk ไม่ซ้อนราว 500 ตัวอักษร · embed ด้วย all-MiniLM-L6-v2 · เก็บใน chromadb · ดึง 8 chunk ต่อคำถาม | fact | pdf p. 4, 6 |
| 3 | Facts RAG: LLM ดึง entity → ความสัมพันธ์เป็น triple → เขียนประโยค fact ของแต่ละ triple แล้วส่ง fact แทน chunk ดิบให้ LLM ตอบ · ใช้ LLM ตัวเดียวกับที่ตอบในการสร้าง fact | fact | pdf p. 5, 7 · Figure 2 · ภาคผนวก C |
| 4 | KG-RAG: ใช้ llm-graph-builder ของ Neo4j สร้าง graph จาก PDF · **schema ของ graph สร้างจากคำถามในชุดข้อมูลที่ใช้ทดสอบ** · ค้น chunk ด้วย embedding แล้วขยายไปเพื่อนบ้านโดยตรงของ chunk | fact | pdf p. 5 |
| 5 | ผู้เขียนเลือก FinanceBench เพราะเชื่อว่าคำถามเกี่ยวกับ filing ของบริษัทมหาชนมีโอกาสน้อยที่ LLM จะจำได้จาก training | interpretation (ของผู้เขียน) | pdf p. 6 |
| 6 | การประเมิน: DeepEval ใช้ GPT-4o เป็น judge · faithfulness = สัดส่วน claim ในคำตอบที่ context รองรับ · hallucination = สัดส่วน context ที่ขัดกับคำตอบ · **ไม่ได้วัดว่าคำตอบตรงกับคำตอบอ้างอิงของ FinanceBench** | fact | pdf p. 6–7 |
| 7 | นิยาม hallucination ในส่วน problem formalization (H = 1 − F จาก RAGAS) ต่างจากตัววัด hallucination ของ DeepEval ที่ใช้จริง ตัวเลขในตารางจึงไม่เป็น 1 − faithfulness | interpretation (ของเรา) | pdf p. 4, 6 |
| 8 | Table 1 faithfulness (Text / Facts / KG): 3B 0.844 / 0.937 / 0.790 · 8B 0.843 / 0.891 / 0.890 · 32B 0.954 / 0.970 / 0.963 · hallucination: 3B 0.704 / 0.679 / 0.660 · 8B 0.659 / 0.658 / 0.532 · 32B 0.395 / 0.594 / 0.407 | fact | pdf p. 7 Table 1 |
| 9 | ผู้เขียนตีความว่า graph ลด hallucination และช่องว่างกว้างกว่าในโมเดลเล็กเพราะโมเดลใหญ่กรอง noise เองได้ · แต่ KG-RAG แย่กว่า Text RAG ในโมเดล 3B และ Facts RAG ของ 32B มี hallucination สูงขึ้น 0.199 | interpretation (ของผู้เขียน) / fact | pdf p. 7 Table 1 |
| 10 | "ลด hallucination 6%" ใน abstract และบทสรุปคำนวณจาก Table 1 ตรงๆ ไม่ได้: faithfulness ของ Facts RAG เพิ่มเฉลี่ย 0.052 ส่วน hallucination ของ Facts RAG เพิ่มขึ้นเฉลี่ย 0.058 และของ KG-RAG ลดลงเฉลี่ย 0.053 · paper ไม่บอกวิธีคำนวณ | open question | pdf p. 2, 9 · คำนวณด้วยสคริปต์ด้านล่าง |
| 11 | ablation ของ KG-RAG: ใช้ triple อย่างเดียว faithfulness สูงสุดทุกโมเดล (0.940, 0.965, 0.988) · แต่ "text only" ใน Table 2 ของ 3B (0.807) ไม่เท่ากับ Text RAG ใน Table 1 (0.844) paper ไม่อธิบาย | fact / open question | pdf p. 7–8 Table 1–2 |
| 12 | token ตอนตอบ (Figure 4 อ่านจากภาพ): Text RAG ราว 6.9 × 10⁵ สำหรับโมเดล Llama และราว 2.5 × 10⁵ สำหรับ Qwen · Facts RAG ราว 1 × 10⁵ ทุกโมเดล · ไม่ชัดว่ารวม token ที่ใช้สร้าง fact หรือไม่ ซึ่งต้องอ่าน chunk ดิบอยู่ดี | fact (อ่านจากภาพ) / open question | pdf p. 7 Figure 4 |
| 13 | งาน DORA–FFIEC: KNN (k = 10) ลด API call จาก 1,975,944 เป็น 2,690 · "734 เท่า" คือสัดส่วนของ API call (1,975,944 / 2,690 = 734.6) แต่ abstract เรียกว่าการลด token · ไม่มีการตรวจว่าข้อขัดกัน 8 จุดที่พบถูกต้องหรือพลาดอะไรไป | fact / interpretation (ของเรา) | pdf p. 2, 8 |
| 14 | HybridRAG ใช้ LLM เลือกระหว่าง text-to-Cypher กับการค้นเวกเตอร์ แต่ไม่ได้ทดสอบกับงานถามตอบ | fact | pdf p. 5 |
| 15 | ผู้เขียนยอมรับว่า graph ที่ทำมือแพงและดูแลยาก ส่วน graph ที่สร้างอัตโนมัติผิดง่ายและใช้การคำนวณมาก และสรุปว่าวิธี graph ไม่ได้มีประสิทธิภาพกว่าเสมอ ขึ้นกับข้อมูล การออกแบบ graph และงาน | interpretation (ของผู้เขียน) | pdf p. 8, 9 |
| 16 | ตัวเลข "ลด token 9–43 เท่า" ที่ [[bastakoti-2026-graph-rag-sentiment]] (p. 1) อ้างว่ามาจากงานนี้ ไม่ปรากฏใน paper นี้ · ช่วงเดียวกันอยู่ใน [[edge-2024-graphrag]] (p. 10) | interpretation (ของเรา) | ค้นทั้งไฟล์ข้อความ ไม่พบ |

เลขหน้า: ไม่มีเลขพิมพ์บนหน้า ใช้ pdf page (pdf p. 1 = ปก HAL)

claim 10 และ 13 คำนวณด้วยสคริปต์ Python จากค่าใน Table 1 (ค่าเฉลี่ยของส่วนต่างสามโมเดล) และ `python -c "print(1975944/2690)"` = 734.6
claim 16 ตรวจด้วย `grep -n "43\|9x\|9 to" raw/pdf/barry-2025-graphrag-finance.txt` ไม่พบตัวเลขนี้ในเนื้อหา

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** FinanceBench 150 คำถาม 84 เอกสารจาก filing ของบริษัทมหาชนสหรัฐ (pdf p. 6) · DORA (กฎหมาย EU) กับ FFIEC IT Handbook (สหรัฐ) (pdf p. 6)
- **โมเดล:** Llama 3.2 3B, Llama 3.1 8B, Qwen 2.5 32B เป็นผู้ตอบและผู้สร้าง fact · GPT-4o เป็น judge (pdf p. 7)
- **การประเมิน:** DeepEval faithfulness และ hallucination ไม่มี significance test ไม่วัดความถูกต้องเทียบคำตอบอ้างอิง (pdf p. 6–7)
- ไม่มีราคา ผลตอบแทน หรือ signal เทรด · ไม่มีการแบ่งช่วงเวลา

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] ในโปรเจกต์ [[statarb-research]] ในฐานะงาน graph RAG บน filing ของบริษัทจริง ดูหน้า [[retrieval-augmented-generation]]
- **บทเรียนเรื่องการออกแบบการทดลอง:** schema ของ KG-RAG สร้างจากคำถามที่ใช้ทดสอบ (claim 4) ซึ่งเทียบได้กับการออกแบบ feature หลังเห็นข้อมูล out-of-sample · H-004 ต้องกำหนดนิยามเส้นหุ้น–หุ้นและ schema จาก in-sample เท่านั้น (interpretation ของเรา)
- **ตัววัดที่ไม่ใช่สิ่งที่เราต้องการ:** faithfulness บอกแค่ว่าคำตอบสอดคล้องกับ context ไม่ได้บอกว่าถูก (claim 6) · Facts RAG สร้าง fact ด้วย LLM ตัวเดียวกับที่ตอบ คำตอบจึงอาจสอดคล้องกับ fact ที่ตัวเองสรุปผิด (interpretation ของเรา)
- **look-ahead:** ผู้เขียนเชื่อว่า LLM จำ filing ไม่ได้ (claim 5) แต่ไม่ได้ทดสอบ · สำหรับ backtest เรายังถือกติกาข้อ 5 ของ pack quant ตามเดิม

## Open questions
- "ลด hallucination 6%" และ "ลด token 80%" คำนวณอย่างไร (claim 10, 12)
- Facts RAG ทำให้คำตอบถูกต้องขึ้นเทียบกับคำตอบอ้างอิงของ FinanceBench หรือแค่สอดคล้องกับ context มากขึ้น
- ถ้า schema ของ graph สร้างจากชุดอื่นที่ไม่ใช่ชุดทดสอบ ผลของ KG-RAG จะเปลี่ยนไหม (claim 4)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[barry-2025-graphrag-finance-explained]]
- paper: [[edge-2024-graphrag]] · [[bastakoti-2026-graph-rag-sentiment]] (อ้างงานนี้) · [[han-2026-rag-vs-graphrag]]
- hypothesis: [[H-004]]
