# Log

บันทึกสิ่งที่ทำกับ vault เรียงตามเวลา เพิ่มบรรทัดใหม่ต่อท้ายเท่านั้น ห้ามแก้หรือลบบรรทัดเก่า
รูปแบบ: `- YYYY-MM-DD · <ingest|ask|experiment|eval|lint|อื่นๆ> · <wikilink ของโน้ตที่เกี่ยวข้อง> · รายละเอียดสั้นๆ · model: <ชื่อโมเดล>`

- 2026-11-30 · ingest · [[marupanthorn-statistical-arbitrage-2025]] · concepts: [[statistical-arbitrage]], [[cointegration]], [[mean-reversion]] · article: [[marupanthorn-statistical-arbitrage-2025-explained]] · model: claude-opus-5-5
- 2026-11-30 · find-paper · [[reading-list]] · ค้นและตรวจ metadata 7 paper ด้าน statistical arbitrage และ hedge ratio (Crossref + OpenAlex) · model: Gemini 4 Hydrogen
- 2026-11-30 · find-paper · [[reading-list]] · ตรวจ metadata 2 paper หลักของ Word2Vec (Mikolov et al. 2013) ผ่าน arXiv + DataCite + OpenAlex · model: Gemini 4 Hydrogen
- 2026-11-30 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับ PDF ทั้ง 2 ฉบับของ Word2Vec ลง raw/pdf/ (ยังไม่ ingest) · model: Gemini 4 Hydrogen
- 2026-11-30 · find-paper · [[reading-list]] · ตรวจ metadata paper Asset Embeddings (Gabaix, Koijen, Richmond, Yogo 2025, NBER w33651) ผ่าน Crossref + OpenAlex · model: Gemini 4 Hydrogen
- 2026-11-30 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับ NBER WP 33651 (Asset Embeddings) ลง raw/pdf/ (58 หน้า ผ่านการตรวจ) · model: Gemini 4 Hydrogen
- 2026-11-30 · ingest · [[popquants-statistical-arbitrage-workshop-2026]] · concepts: [[statistical-arbitrage]], [[cointegration]], [[mean-reversion]], [[asset-embeddings]] (ใหม่), [[look-ahead-bias]] (ใหม่) · article: [[popquants-statistical-arbitrage-workshop-2026-explained]] · OCR tesseract p. 1–54 + โมเดลอ่านซ้ำ p. 34–36, 50, 53 · model: claude-opus-5-5
- 2026-11-30 · ingest · [[popquants-13f-word2vec-strategy3-2026]] · concepts: [[statistical-arbitrage]], [[asset-embeddings]], [[look-ahead-bias]] · เพิ่มหมายเหตุ cross-link ใน [[popquants-statistical-arbitrage-workshop-2026]] · ไม่เขียนบทความแยก · model: claude-opus-5-5
- 2026-11-30 · hypothesis · [[H-001]], [[H-002]] · สร้างโปรเจกต์ [[statarb-research]] (code_repo: doo3012/statistical-arbitrage) · hypothesis ใหม่ 2 ข้อ status: idea · model: claude-opus-5-5
- 2026-11-30 · ingest-paper · [[mikolov-2013-word2vec]] · basis: working_paper (arXiv v3) · article: [[mikolov-2013-word2vec-explained]] · concepts: [[asset-embeddings]] · หมายเหตุใน [[H-002]] · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-11-30 · ingest-paper · [[mikolov-2013-phrases]] · basis: fulltext (NIPS 2013 proceedings) · article: [[mikolov-2013-phrases-explained]] · concepts: [[asset-embeddings]] · หมายเหตุใน [[H-002]] · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-11-30 · ingest-paper · [[gabaix-2025-asset-embeddings]] · basis: working_paper (NBER w33651) · article: [[gabaix-2025-asset-embeddings-explained]] · concepts: [[asset-embeddings]], [[look-ahead-bias]] · หมายเหตุใน [[H-002]] · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-12-01 · hypothesis · [[H-002]] · เพิ่มแผนการเทียบ (ร่าง): RS-L-Min (PCA บน holdings จาก [[gabaix-2025-asset-embeddings]]) เป็น baseline หลักของ Word2Vec · บันทึกการตัดสินใจใน [[statarb-research]] · ยังเป็น status: idea · model: claude-opus-5-5
- 2026-12-01 · hypothesis · [[H-002]] · ตัดสินใจใช้ SEC Form 13F ระดับผู้ยื่นเป็นข้อมูล holdings ของทุกวิธี · บันทึกข้อจำกัดจาก [[gabaix-2025-asset-embeddings]] และการตัดสินใจใน [[statarb-research]] · ยังเป็น status: idea · model: claude-opus-5-5
- 2026-12-01 · ingest · [[acumen-dense-sparse-embeddings-2024]] · concepts: [[embeddings]] (ใหม่), [[asset-embeddings]] · ตารางเปรียบเทียบอ่านจากภาพ · ไม่เขียนบทความแยก · model: claude-opus-5-5
- 2026-12-01 · find-paper · [[reading-list]] · ตรวจ metadata 6 paper ด้าน Dense vs Sparse Embeddings และ Hybrid Search (Crossref + OpenAlex + DataCite + arXiv) · model: Gemini 4 Hydrogen
- 2026-12-01 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับ Luan 2021, Thakur 2021 BEIR, Chen 2024 M3-Embedding ลง raw/pdf/ (ยังไม่ ingest) · model: Gemini 4 Hydrogen
- 2026-12-01 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับ Avellaneda & Lee (2008/2010) จากคลัง NYU Courant ลง raw/pdf/avellaneda-2010-statistical-arbitrage-wp.pdf (45 หน้า ผ่านการตรวจ) · model: Gemini 4 Hydrogen
- 2026-12-01 · ingest-paper · [[avellaneda-2010-statistical-arbitrage]] · basis: working_paper (2008-06-30) · article: [[avellaneda-2010-statistical-arbitrage-explained]] · concepts: [[statistical-arbitrage]], [[mean-reversion]], [[cointegration]], [[look-ahead-bias]] · หมายเหตุใน [[H-001]] · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-12-01 · find-paper · [[reading-list]] · ตรวจ metadata 7 paper ด้าน Graph RAG และการประยุกต์ในตลาดหุ้น/การเงิน (Crossref + OpenAlex + DataCite + arXiv) · model: Gemini 4 Hydrogen
- 2026-12-01 · ingest-paper · [[luan-2021-sparse-dense]] · basis: working_paper (arXiv v3) · article: [[luan-2021-sparse-dense-explained]] · concepts: [[embeddings]] (แย้งฝั่ง dense ดีกว่าเสมอ, ตอบคำถาม hybrid บางส่วน) · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-12-01 · ingest-paper · [[thakur-2021-beir]] · basis: working_paper (arXiv v4) · article: [[thakur-2021-beir-explained]] · concepts: [[embeddings]] (ยืนยัน) · หมายเหตุใน [[H-002]] เรื่อง similarity function · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-12-01 · ingest-paper · [[chen-2024-m3-embedding]] · basis: fulltext (Findings of ACL 2024) · article: [[chen-2024-m3-embedding-explained]] · concepts: [[embeddings]] (ยืนยัน) · reading-list ✅ 📄 📖 · model: claude-opus-5-5
- 2026-12-01 · find-paper · [[reading-list]] · ตรวจ metadata LightRAG (Findings of EMNLP 2025) และ Zep/Graphiti (arXiv:2501.13956) คู่กับ GraphRAG (Edge et al. 2024) · model: Gemini 4 Hydrogen
- 2026-12-01 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับ GraphRAG (Edge 2024), LightRAG (Guo 2025), Zep/Graphiti (Rasmussen 2025) ลง raw/pdf/ (ยังไม่ ingest) · model: Gemini 4 Hydrogen
- 2026-12-01 · find-paper · [[reading-list]] · ดาวน์โหลดและตรวจต้นฉบับอีก 6 paper ด้าน Graph RAG การเงินและการเปรียบเทียบ (Bastakoti 2026, Lee 2026, Li 2025 FinKario, Barry 2025, Kumar 2026, Han 2026) ลง raw/pdf/ · model: Gemini 4 Hydrogen
- 2026-12-01 · hypothesis · [[H-003]], [[H-004]] · สร้าง hypothesis ใหม่ 2 ข้อ status: idea · ร่าง "โปรโตคอลเลือกคู่ v1" ใน [[statarb-research]] ให้ [[H-002]], [[H-003]], [[H-004]] ใช้ร่วม · บันทึกการตัดสินใจ · model: claude-opus-5-5
- 2026-12-01 · ingest-paper · [[edge-2024-graphrag]] · basis: working_paper (arXiv v2) · article: [[edge-2024-graphrag-explained]] · concepts: [[retrieval-augmented-generation]] (ใหม่), [[look-ahead-bias]] · หมายเหตุใน [[H-004]] · reading-list ✅ 📄 📖 · model: claude-opus-5-5
