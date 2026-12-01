---
type: paper
citekey: lee-2026-stock-kg-reasoning
title: "Knowledge Graph Construction for Stock Markets with LLM-Based Explainable Reasoning"
authors: ["Cheonsol Lee", "Youngsang Jeong", "Jeongyeol Shin", "Huiju Kim", "Jidong Kim"]
year: 2026
journal: ""
doi: "10.48550/arXiv.2601.11528"
url: "https://arxiv.org/abs/2601.11528"
working_paper: "arXiv:2601.11528v1 (ตราประทับ arXiv 16 Nov 2025) · หน้าแรกระบุ CIKM '25 (Seoul, 10–14 Nov 2025) 6 หน้า · ไม่มี DOI ของ ACM ในไฟล์"
verified_against: working_paper
status: ingested
text_origin: text-layer
ocr_by: ""
summary: "graph หุ้นเกาหลี 2,879 บริษัท (2023–2025) ใน Neo4j สร้างจากข้อมูลโครงสร้าง (ราคา, PER/PBR, งบการเงิน, sector, คู่แข่ง) ไม่ใช้ LLM สร้าง graph · GPT-4.1 แปลงคำถามเป็น Cypher แล้วสรุปคำตอบ · มีแค่ case study สองกรณี ไม่มีการวัดผลเชิงปริมาณ และ query ตัวอย่างไม่ตรงกับที่เนื้อความบรรยาย"
model: "claude-opus-5-5"
tags: [paper, rag, knowledge-graph, finance]
created: 2026-12-01
---

# Knowledge Graph Construction for Stock Markets with LLM-Based Explainable Reasoning

> อ่านจาก arXiv v1 `raw/pdf/lee-2026-stock-kg-reasoning-wp.pdf` 6 หน้า sha256 `cad8b0fdeb33…` · metadata ตรวจโดย `find-paper` แล้ว
> · **basis: working paper** หน้าแรกระบุว่าเป็นบทความใน CIKM '25 แต่ไฟล์ที่อ่านเป็นฉบับ arXiv ไม่รู้ว่าตรงกับฉบับใน proceedings หรือไม่
> · **ไม่มีเลขหน้าพิมพ์** เลขหน้าที่อ้างเป็น pdf page · อ่านครบทุกหน้ารวมภาคผนวก · Figure 1–3 เป็นภาพ อ่านจากภาพ

## สรุป 3 บรรทัด
- สร้าง knowledge graph ของตลาดหุ้นเกาหลีใน Neo4j จาก API ข้อมูลโครงสร้าง (ราคารายวัน, PER/PBR, งบการเงิน, sector) และรายชื่อคู่แข่งจากรายงาน Company Wise ได้ 2,879 บริษัท ช่วง 2023–2025 (pdf p. 2–3)
- GPT-4.1 แปลงคำถามภาษาธรรมชาติเป็นคำสั่ง Cypher รัน query แล้วสรุปคำตอบจากผล (pdf p. 3)
- ผลมีแค่ case study สองกรณี (Samsung กับ SK Hynix และการคัดหุ้นกลุ่ม semiconductor) ไม่มีตัววัด ไม่มี baseline และไม่มีการทดสอบกับผลตอบแทน (pdf p. 3–4)

## Claim table
| # | Claim | ประเภท | หลักฐาน (หน้า/ตาราง) |
|---|---|---|---|
| 1 | ผู้เขียนมาจาก Hana Institute of Technology, TelePIX, Qraft Technologies และ BISTelligence (เกาหลี) | fact | pdf p. 1 |
| 2 | ข้อมูล: ราคารายวันและ PER/PBR จาก KIS Developers API · งบการเงินจาก OpenDART · ข้อมูลบริษัทและ sector จาก KRX API · ความสัมพันธ์คู่แข่งจากส่วน "Competitor Analysis" ของรายงาน Company Wise เสริมด้วย web crawling · 2,879 บริษัท ช่วง 2023–2025 | fact | pdf p. 2 |
| 3 | schema: node 8 ชนิด (Company, Sector, Indicator, StockPrice, FinancialStatements, Date, Quarter, Year) และความสัมพันธ์ 11 ชนิด รวม COMPETES_WITH ระหว่างบริษัท · graph สร้างด้วย Cypher จากข้อมูลโครงสร้าง ไม่ได้ใช้ LLM ดึงความสัมพันธ์ | fact | pdf p. 2–3 Figure 3, Table 1 · pdf p. 5 Table 2 |
| 4 | ตาม schema งบการเงินผูกกับงวด (FOR_QUARTER, FOR_YEAR) ไม่มีวันเผยแพร่ และ COMPETES_WITH ไม่มีวันที่ · รายชื่อคู่แข่งเก็บเป็น list ใน property ของบริษัท · graph นี้จึงสร้างภาพ ณ วันในอดีตไม่ได้ | interpretation (ของเรา) | pdf p. 3 Figure 3 · pdf p. 5 Table 2 |
| 5 | การใช้ LLM: GPT-4.1 ได้ schema ใน system prompt → แปลงคำถามเป็น Cypher ด้วย LangChain → รัน query → ส่งคำถาม, Cypher และผลให้ LLM เขียนคำตอบ | fact | pdf p. 3 |
| 6 | ไม่มีการประเมินเชิงปริมาณ: ไม่มีชุดคำถาม ไม่มีตัววัดความถูกต้องของ Cypher หรือคำตอบ ไม่มี baseline มีเพียง case study สองกรณี | fact | pdf p. 3–6 |
| 7 | Case study 1: เนื้อความบอกว่าระบบเดินตามเส้น COMPETES_WITH เพื่อหาคู่แข่ง แต่ Cypher ใน Listing 2 ระบุรหัสหุ้นทั้งสองตัวตรงๆ และไม่มี COMPETES_WITH | fact / interpretation (ของเรา) | pdf p. 3–5 Listing 2 |
| 8 | Case study 2: เนื้อความบอกว่าคำนวณค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐานของ sector เป็นฐานเทียบ แต่ Cypher ใน Listing 3 ไม่มีการรวมค่า และกรองด้วย PER < 10 หรือ PBR < 1 หรือ EPS > 0 (เงื่อนไข "หรือ" ซึ่งกว้างมาก) · การจัดหุ้นเป็นกลุ่ม "ราคาถูก" กับ "เติบโต" ทำโดย LLM | fact / interpretation (ของเรา) | pdf p. 4–6 Listing 3 |
| 9 | เกณฑ์ของกลุ่ม "เติบโต" เขียนต่างกันสองแบบ (EPS ค่อนข้างสูง ใน pdf p. 4 · EPS มีแนวโน้มเพิ่ม ใน pdf p. 6) และชื่อบริษัทเขียนต่างกัน (Oditek กับ O-DITEC) | fact | pdf p. 4, 6 |
| 10 | ข้อมูลรายปีของ 2025 ใช้ในการเทียบเหมือนปีเต็ม ทั้งที่ arXiv v1 ลงวันที่ 16 Nov 2025 ซึ่งยังไม่จบปี paper ไม่ได้บอกว่าใช้ข้อมูลถึงเมื่อไร | open question | pdf p. 1, 3–4 |
| 11 | ผู้เขียนอ้างว่ายังไม่มีงานใดใช้ LLM แปลงคำถามเป็น query ของ graph กับข้อมูลการเงิน · แต่ [[barry-2025-graphrag-finance]] (ฝาก HAL ม.ค. 2025) ใช้ text-to-Cypher กับเอกสารกฎหมายการเงินแล้ว (pdf p. 5) | interpretation (ของผู้เขียน) / interpretation (ของเรา) | pdf p. 2 |
| 12 | ผู้เขียนยอมรับว่าใช้แค่ความสัมพันธ์แบบคู่แข่ง ยังไม่มีห่วงโซ่อุปทาน เครือข่ายผู้ถือหุ้น หรืออิทธิพลข้าม sector และจำกัดที่ตลาดเกาหลี · เสนอเพิ่มมิติเวลาในอนาคต | interpretation (ของผู้เขียน) | pdf p. 4 |
| 13 | case study 2 คือการให้ LLM คัดหุ้น "ราคาถูก" และ "เติบโต" จากข้อมูลย้อนหลัง ถ้านำผลแบบนี้ไป backtest จะชนกติกาข้อ 5 ของ pack quant เพราะ GPT-4.1 อาจรู้ผลของช่วงนั้นแล้ว | interpretation (ของเรา) | pdf p. 4, 6 |
| 14 | รายการอ้างอิงบางรายการระบุข้อมูลน้อย และมีรายการหนึ่งลงปี 2026 (NeurIPS) ในบทความที่ตีพิมพ์ปี 2025 เรายังไม่ได้ตรวจว่ามีอยู่จริง | open question | pdf p. 4 รายการอ้างอิง [11] |

เลขหน้า: ไม่มีเลขพิมพ์บนหน้า ใช้ pdf page (1–6)

## วิธีการ (data, universe, period, signal)
- **ข้อมูล:** หุ้นจดทะเบียนเกาหลี 2,879 บริษัท 2023–2025 จาก KIS, OpenDART, KRX และ Company Wise (pdf p. 2)
- **graph:** Neo4j สร้างด้วย Cypher จากข้อมูลโครงสร้าง ขนาด "หลายล้าน" node และเส้น (pdf p. 3)
- **LLM:** GPT-4.1 ผ่าน LangChain สำหรับแปลงคำถามและเขียนคำตอบ (pdf p. 3)
- **การประเมิน:** case study 2 กรณี ไม่มีตัววัด (pdf p. 3–6)
- ไม่มี signal เทรด ไม่มีพอร์ต ไม่มีการแบ่งช่วงเวลา

## ใช้กับงานเราอย่างไร
- เกี่ยวกับ [[H-004]] และ [[H-005]] ในโปรเจกต์ [[statarb-research]] ดูหน้า [[retrieval-augmented-generation]]
- **ส่วนที่ใช้ได้:** ความสัมพันธ์คู่แข่งจากรายงานนักวิเคราะห์ (Company Wise) เป็นแหล่งคู่หุ้นอีกแบบที่ไม่ต้องใช้ LLM อาจใช้เป็น baseline ตัวเลือกเพิ่มเติมคู่กับ "คู่ใน industry เดียวกัน" ของโปรโตคอล v1 ข้อ 8 ถ้ามีข้อมูลย้อนหลังแบบ point-in-time (interpretation ของเรา)
- **ส่วนที่ใช้ไม่ได้:** ไม่มีวันเผยแพร่ของงบหรือวันที่ของความสัมพันธ์ (claim 4) และไม่มีการวัดผลใดๆ (claim 6) จึงไม่ใช่หลักฐานว่าวิธีนี้ช่วยเลือกคู่หรือช่วยลงทุนได้
- ต่างจากงานเรา: graph นี้ใช้ LLM แค่ตอนถาม ไม่ได้ใช้สร้าง graph ซึ่งตรงกับแนวของ H-004 และ H-005 ที่ไม่ใช้ LLM สร้าง graph · แต่ผลที่ได้คือคำตอบเชิงบรรยาย ไม่ใช่คะแนนความคล้ายของคู่

## Open questions
- รายชื่อคู่แข่งจาก Company Wise มีย้อนหลังเป็นรายงวดหรือไม่ และมีแหล่งแบบเดียวกันสำหรับหุ้นสหรัฐหรือไม่ (ยังไม่มี source ใน vault)
- Cypher ที่ GPT-4.1 สร้างถูกบ่อยแค่ไหน paper ไม่ได้วัด (claim 6–8)
- ข้อมูลปี 2025 ใช้ถึงวันไหน (claim 10)

## เกี่ยวข้องกับ
- concept: [[retrieval-augmented-generation]] · [[look-ahead-bias]]
- บทความ: [[lee-2026-stock-kg-reasoning-explained]]
- paper: [[barry-2025-graphrag-finance]] (text-to-Cypher ก่อนหน้า) · [[bastakoti-2026-graph-rag-sentiment]]
- hypothesis: [[H-004]] · [[H-005]]
