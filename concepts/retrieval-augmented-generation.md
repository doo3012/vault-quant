---
type: concept
title: "Retrieval-Augmented Generation (RAG และ GraphRAG)"
summary: "ให้ LLM ตอบคำถามจากเอกสารภายนอกโดยดึงข้อความที่เกี่ยวข้องมาใส่ context · vector RAG ดึงด้วย embedding ตอบคำถามเฉพาะจุดได้ดี · GraphRAG สร้าง knowledge graph ด้วย LLM แล้วสรุปเป็น community เพื่อตอบคำถามระดับทั้งคลัง"
aliases: ["RAG", "vector RAG", "GraphRAG", "Graph RAG", "knowledge graph", "query-focused summarization"]
model: "claude-opus-5-5"
tags: [concept]
created: 2026-12-01
---

# Retrieval-Augmented Generation (RAG และ GraphRAG)

## นิยาม
ระบบที่ใช้ query ของผู้ใช้ดึงข้อมูลจากแหล่งภายนอก แล้วใส่ข้อมูลนั้นลงใน prompt ให้ LLM สร้างคำตอบ เหมาะเมื่อข้อมูลทั้งหมดใหญ่เกิน context window ของ LLM
([[edge-2024-graphrag]] p. 2)

## ทำไมสำคัญ
เป็นหัวข้อที่ผู้ใช้ต้องการศึกษาก่อน pre-register [[H-004]] และการเลือกระหว่าง embedding แบบ dense, sparse หรือ graph เป็นแกนของการค้นในระบบเหล่านี้ (ดู [[embeddings]])

## สิ่งที่เรารู้ตอนนี้
- **vector RAG** ดึงข้อความที่ใกล้ query ในพื้นที่ embedding ตอบคำถามที่คำตอบอยู่ในข้อความไม่กี่ชิ้นได้ดี แต่ตอบคำถามที่ต้องเข้าใจทั้งคลัง เช่น "ธีมหลักของข้อมูลชุดนี้คืออะไร" ไม่ได้
  ([[edge-2024-graphrag]] p. 1–2 interpretation ผู้เขียน)
- **GraphRAG** ให้ LLM ดึง entity, relationship และ claim จากเอกสารมาสร้าง graph แบ่ง community แบบลำดับชั้นด้วย Leiden แล้วสรุปแต่ละ community ไว้ล่วงหน้า
  ตอนถามจึงสรุปจาก community แทนการดึงข้อความ ([[edge-2024-graphrag]] p. 4–6)
- บนคลังข้อความราว 1 ล้าน token สองชุด GraphRAG ชนะ vector RAG ด้าน comprehensiveness และ diversity ตามการตัดสินของ LLM ส่วน vector RAG ให้คำตอบตรงประเด็นกว่า
  ([[edge-2024-graphrag]] p. 9)
- ข้อจำกัด: graph มาจากการสรุปของ LLM ซึ่งอาจเติมความสัมพันธ์ที่ไม่ได้เขียนไว้ (p. 5) · การประเมินไม่มีคำตอบอ้างอิง ใช้ LLM ตัดสิน และยังไม่ได้วัดอัตราการแต่งข้อมูล
  ([[edge-2024-graphrag]] p. 5, 6–8, 11)
- ขั้นการค้นใน vector RAG คือปัญหาเดียวกับที่ [[luan-2021-sparse-dense]], [[thakur-2021-beir]] และ [[chen-2024-m3-embedding]] ศึกษา ซึ่งพบว่า sparse, dense และ hybrid เหมาะกับงานต่างกัน (interpretation เรา)
- ถ้าใช้ LLM สร้าง graph เพื่อ backtest จะเสี่ยง look-ahead ตามกติกาข้อ 5 ของ pack quant ดู [[look-ahead-bias]]

## หลักฐาน
| source | เพิ่ม / ยืนยัน / แย้ง | สรุปหนึ่งบรรทัด | ที่มา |
|---|---|---|---|
| [[edge-2024-graphrag]] | เพิ่ม | นิยาม vector RAG กับ GraphRAG · pipeline สร้าง graph ด้วย LLM + Leiden · ชนะ vector RAG บนคำถามระดับทั้งคลังตามการตัดสินของ LLM | p. 1–11 |

## ข้อมูลที่ขัดกัน
(ยังไม่มี)

## คำถามที่ยังเปิด
- RAG กับ GraphRAG เทียบกันอย่างไรบนงานที่มีคำตอบอ้างอิงชัดเจน (มี paper ของ Han et al. 2026 ใน `reading-list.md` ที่ยังไม่ได้ ingest)
- วิธี graph ที่เบากว่า เช่น LightRAG และ graph ที่มีมิติเวลาอย่าง Zep/Graphiti (อยู่ใน `reading-list.md` ยังไม่ได้ ingest)
- งานที่ใช้ graph RAG กับข้อมูลการเงินจัดการเรื่อง look-ahead และการแต่งความสัมพันธ์อย่างไร

## เกี่ยวข้องกับ
- [[embeddings]] · [[asset-embeddings]] · [[look-ahead-bias]]
- [[edge-2024-graphrag-explained]]
