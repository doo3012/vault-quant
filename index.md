# Index

<!-- สร้างด้วย scripts/build_index.py จาก frontmatter ของทุกโน้ต ห้ามแก้ไฟล์นี้ตรงๆ ถ้าบรรทัดไหนไม่ชัด ให้แก้ field `summary` ของโน้ตนั้นแล้วรันสคริปต์ใหม่ -->

vault: **vault-quant** · 53 โน้ต

## sources (4)

- [[acumen-dense-sparse-embeddings-2024]] — บทความภาพรวมจากบล็อกบริษัทที่ปรึกษา: sparse embeddings (one-hot, BoW, TF-IDF) ตีความง่ายแต่ไม่จับความหมาย · dense embeddings (word2vec, GloVe, BERT) จับความหมายแต่ตีความยาก · ไม่มีการทดลองหรือการอ้างอิง ใช้เป็นคำนิยามได้ ไม่ใช่หลักฐาน (status: ingested · doc_type: article)
- [[marupanthorn-statistical-arbitrage-2025]] — สไลด์บรรยาย StatArb 71 หน้า: นิยาม spread ที่ stationary, เครื่องมือทดสอบ (ADF, Johansen, Shapiro–Wilk, half-life, mean crossing) และกรณีศึกษา latency · cash-and-carry · funding rate · crack spread ไม่มีผล backtest (status: ingested · doc_type: other)
- [[popquants-13f-word2vec-strategy3-2026]] — สไลด์ 18 หน้าอธิบายกฎในโค้ด Strategy 3 ของ PopQuants: vote จาก z-score 60 วัน → ค่าเฉลี่ยไม่ถ่วงน้ำหนัก → กรอง Depth ≥ 1, Consistency > 0.5 → long 1 ตัว short 1 ตัว ±50% หรือ flat · universe สอน 4 หุ้น (status: ingested · doc_type: other)
- [[popquants-statistical-arbitrage-workshop-2026]] — สไลด์ workshop 98 หน้า: จาก price discovery สู่ pairs trading (AMAT/LRCX), triangulated votes หลายคู่ และการเลือกคู่ด้วย 13F + Word2Vec พร้อมผล backtest ที่ผู้สอนรันเองแบบไม่มีการแบ่ง out-of-sample (status: ingested · doc_type: other)

## concepts (7)

- [[asset-embeddings]] — แทนหุ้นแต่ละตัวด้วยเวกเตอร์ที่เรียนจากพอร์ตของนักลงทุนสถาบัน (13F / holdings ระดับกองทุน) · อธิบาย valuation และ comovement ได้ดีตาม Gabaix et al. แต่ยังไม่มีหลักฐานว่าใช้เลือกคู่ pairs trading แล้วทำกำไร
- [[cointegration]] — cointegration คือ linear combination ของ series ที่ non-stationary ที่ได้ผลเป็น stationary · ทดสอบด้วย ADF (spread เดียว) หรือ Johansen (หลาย series) ก่อนใช้ spread เทรด
- [[embeddings]] — เวกเตอร์ตัวเลขที่แทนคำ เอกสาร หรือสิ่งของ · sparse (one-hot, BoW, TF-IDF) มิติสูง ตีความง่าย ไม่จับความหมาย · dense (word2vec, GloVe, BERT) มิติต่ำ จับความหมายแต่ตีความยาก · asset embeddings คือการนำแนวคิดนี้มาใช้กับหุ้น
- [[look-ahead-bias]] — การใช้ข้อมูลที่ยังไม่มีให้ใช้ ณ เวลาตัดสินใจ ทำให้ backtest ดีเกินจริง · กันได้ด้วยการเลื่อน position หนึ่งงวดและใช้วันที่ข้อมูลเผยแพร่จริง (เช่น 13F ยื่นภายใน 45 วัน)
- [[mean-reversion]] — process ที่ดึงกลับสู่ค่าเฉลี่ย · รูป AR(1) / Ornstein–Uhlenbeck · วัดความเร็วด้วย half-life และจำนวนครั้งที่ตัดค่าเฉลี่ย
- [[retrieval-augmented-generation]] — ให้ LLM ตอบคำถามจากเอกสารภายนอกโดยดึงข้อความที่เกี่ยวข้องมาใส่ context · vector RAG ดีกับคำถามขั้นเดียวเชิงรายละเอียด · GraphRAG ดีกับคำถามหลายขั้นหรือระดับทั้งคลังแต่แพงกว่า · ไม่มีฝ่ายชนะตลอด และการให้ LLM ตัดสินมี position bias
- [[statistical-arbitrage]] — StatArb คือการสร้างพอร์ตที่มูลค่าเป็น spread แบบ stationary แล้วเทรดเมื่อ spread เบี่ยงจากค่าเฉลี่ย · รวม pairs, triangulated votes, cash-and-carry, funding rate · สอง source ใช้วิธีสร้าง spread ต่างกัน

## articles (19)

- [[avellaneda-2010-statistical-arbitrage-explained]] — บทความอ่านเข้าใจ: แยกผลตอบแทนหุ้นเป็นส่วนของ factor (ETF หรือ PCA) กับ residual แล้วเทรด residual แบบ OU ด้วย s-score · ผลลดลงหลัง 2002 · ใช้เป็นแบบของ H-001 ได้ แต่ไม่ได้ตอบว่า β ดีกว่า 1:1 (status: draft)
- [[barry-2025-graphrag-finance-explained]] — บทความอ่านเข้าใจ: ทีม BNP Paribas แปลง chunk ของ filing เป็น fact สั้นๆ ด้วย LLM แล้วพบว่า faithfulness สูงขึ้นและใช้ token น้อยลง · แต่ตัววัดดูแค่ความสอดคล้องกับ context ตัวเลขหลักใน abstract ตรวจกับตารางไม่ได้ และ schema ของ graph สร้างจากคำถามทดสอบ · บทเรียนสำหรับ H-004 คือเรื่องการออกแบบการทดลองมากกว่าวิธี (status: draft)
- [[bastakoti-2026-graph-rag-sentiment-explained]] — บทความอ่านเข้าใจ: Graph-RAG สองขั้นที่ขยายการค้นจากหุ้นตัวหนึ่งไปหุ้นเพื่อนบ้านตามเส้น sentiment จากข่าว · ได้ entity ครบขึ้นแต่คุณภาพคำตอบเท่าเดิม · การประเมินพึ่งคำตอบจาก LLM ตัวเดียวกัน · ไม่มีการทดสอบกับราคา จึงยังไม่ใช่หลักฐานสำหรับการเลือกคู่หุ้น (status: draft)
- [[chen-2024-m3-embedding-explained]] — บทความอ่านเข้าใจ: โมเดลที่ให้คะแนนการค้นสามแบบจากการ encode ครั้งเดียว ผลที่ sparse ชนะ dense บนเอกสารยาว hybrid ที่ดีที่สุด และเหตุที่น้ำหนัก hybrid ต้องกำหนดล่วงหน้าถ้าจะใช้กับการเลือกคู่หุ้น (status: draft)
- [[edge-2024-graphrag-explained]] — บทความอ่านเข้าใจ: vector RAG กับ GraphRAG ต่างกันตรงไหน GraphRAG สร้าง graph และ community อย่างไร ผลที่ LLM ตัดสินว่าดีกว่า และเหตุที่นำมาใช้กับการเลือกคู่หุ้นตรงๆ ไม่ได้ (status: draft)
- [[gabaix-2025-asset-embeddings-explained]] — บทความอ่านเข้าใจ: ทำไม holdings จึงเป็นข้อมูลที่ดีสำหรับแทนบริษัท วิธีประมาณ embedding สามแบบ ผลบน benchmark สามตัว และทำไมผลนี้ยังไม่ใช่หลักฐานว่าเลือกคู่ pairs trading ได้ดี (status: draft)
- [[graph-rag-for-h-004]] — คำตอบ ask-wiki: vault มี paper graph RAG 9 ชิ้น แต่ไม่มีชิ้นใดทดสอบการเลือกคู่หุ้น ชิ้นเดียวที่ backtest (FinKario) มีข้อบกพร่อง · ความรู้ที่ได้คือความเสี่ยง (look-ahead, graph ไม่มีเวลา, เส้นผิดเรื่องเวลา, การทดลองที่รั่ว) และแนวออกแบบสำหรับ H-004 · พร้อมรายการที่ vault ยังไม่มี (status: draft · project: statarb-research)
- [[guo-2025-lightrag-explained]] — บทความอ่านเข้าใจ: LightRAG ตัดขั้น community ของ GraphRAG ออก ค้น entity และ relation ด้วย keyword สองระดับ ชนะ RAG แบบ chunk ชัดเจนแต่สูสีกับ GraphRAG ยกเว้นด้าน diversity ถูกกว่ามากตอนค้นและตอนเพิ่มข้อมูล และทำไมยังใช้เลือกคู่หุ้นตรงๆ ไม่ได้ (status: draft)
- [[han-2026-rag-vs-graphrag-explained]] — บทความอ่านเข้าใจ: เทียบ RAG กับ GraphRAG สี่แบบภายใต้ setting เดียวกัน ผลที่แต่ละฝ่ายชนะคนละงาน ต้นทุนของ graph และ position bias ของ LLM-as-a-judge ที่ทำให้ต้องอ่านผลของ Edge et al. อย่างระวัง (status: draft)
- [[kumar-2026-finreflectkg-explained]] — บทความอ่านเข้าใจ: benchmark 755 คำถามจาก 10-K ของ S&P 100 วัดว่าตัวตรวจ hallucination ทำงานอย่างไรเมื่อได้ triplet ที่ LLM ดึงมาโดยไม่ตรวจ · ตัวตรวจส่วนใหญ่แย่ลงมาก ยกเว้นแบบ embedding · ข้อผิดพลาดที่พบบ่อยที่สุดคือเวลาไม่ตรง · และ F1 ในตารางหลอกตาเพราะคลาสไม่สมดุล (status: draft)
- [[lee-2026-stock-kg-reasoning-explained]] — บทความอ่านเข้าใจ: graph หุ้นเกาหลี 2,879 บริษัทสร้างจากข้อมูลโครงสร้างโดยไม่ใช้ LLM แล้วให้ GPT-4.1 แปลงคำถามเป็น Cypher · มีแค่ case study สองกรณีที่ query ไม่ตรงกับคำบรรยาย ไม่มีการวัดผล · สิ่งที่ใช้ได้กับงานเราคือแนวคิดใช้รายชื่อคู่แข่งจากรายงานนักวิเคราะห์เป็นแหล่งคู่หุ้น (status: draft)
- [[li-2025-finkario-explained]] — บทความอ่านเข้าใจ: FinKario ให้ LLM สร้าง graph จากบทวิเคราะห์หุ้นจีนแล้วทำนายขึ้น/ลงรายสัปดาห์ backtest ราว 6 เดือนดูดีมาก แต่ไม่มีค่าธรรมเนียม ไม่มี significance test ผลกระจุกช่วง rally ก.พ. 2025 accuracy นำ baseline แค่ 0.006 และ LLM อาจรู้อนาคต · ใช้เป็นตัวอย่างว่าทำไมโปรโตคอล v1 ต้องเข้ม (status: draft)
- [[luan-2021-sparse-dense-explained]] — บทความอ่านเข้าใจ: ทำไม dense encoder ขนาดคงที่จับการซ้อนของคำได้แย่ลงเมื่อเอกสารยาว ผลทดลองที่ BM25 ชนะ BERT และวิธี hybrid ที่รวมคะแนน sparse กับ dense ด้วยน้ำหนักเดียว (status: draft)
- [[marupanthorn-statistical-arbitrage-2025-explained]] — บทความอ่านเข้าใจ: StatArb ตามสไลด์นี้คือการสร้าง spread ที่ stationary ตรวจด้วยสถิติ 5 ตัว แล้วใช้กับ 4 กรณีศึกษา พร้อมจุดที่สไลด์พิมพ์ผิดหรือขัดกันเอง (status: draft)
- [[mikolov-2013-phrases-explained]] — บทความอ่านเข้าใจ: เทคนิคสามอย่างที่ทำให้ Word2Vec เร็วและแม่นขึ้น ผลเทียบ NEG กับ hierarchical softmax ที่กลับด้านระหว่างคำกับ phrase และความหมายต่อการใช้กับพอร์ต 13F (status: draft)
- [[mikolov-2013-word2vec-explained]] — บทความอ่านเข้าใจ: CBOW กับ Skip-gram คืออะไร ทำไมเร็วกว่าโมเดลก่อนหน้า วัดผลอย่างไร และต่างจากการนำไปใช้กับพอร์ต 13F ของ PopQuants ตรงไหน (status: draft)
- [[popquants-statistical-arbitrage-workshop-2026-explained]] — บทความอ่านเข้าใจ: workshop สร้าง StatArb สามขั้น (pairs → triangulated votes → 13F Word2Vec) เน้นเหตุผลทางเศรษฐกิจก่อนสถิติ แต่ผลที่แสดงยังไม่มี out-of-sample (status: draft)
- [[rasmussen-2025-zep-graphiti-explained]] — บทความอ่านเข้าใจ: Graphiti เก็บเวลาสองแกน (เวลาที่ fact เป็นจริง กับเวลาที่ระบบรับรู้) และใช้ LLM ปิดช่วงเวลาของ fact เก่าแทนการลบ · ผลบน LongMemEval ดีกว่าการใส่บทสนทนาเต็มด้วย context น้อยกว่ามาก · ตัวเลขเปอร์เซ็นต์ใน paper เป็นแบบสัมพัทธ์ · แนวคิดสองแกนเวลาใช้กับ point-in-time backtest ได้ แต่ตัวระบบใช้ LLM จึงมี look-ahead (status: draft)
- [[thakur-2021-beir-explained]] — บทความอ่านเข้าใจ: benchmark 18 ชุดข้อมูลที่วัดการค้นเอกสารนอกโดเมนที่ฝึก ผลที่ BM25 ชนะ dense หลายตัว เหตุที่ผลในโดเมนหลอกตา และ bias ของชุดประเมิน · บทเรียนสำหรับการออกแบบการทดสอบ H-002 (status: draft)

## projects (1)

- [[statarb-research]] — วิจัย pairs trading / StatArb ในหุ้น: วิธีสร้าง spread (hedge ratio vs 1:1) และวิธีเลือกคู่สามวิธี (Word2Vec, hybrid dense+BM25, GraphRAG) บน 13F เทียบ baseline ภายใต้โปรโตคอลร่วม v1 (status: active)

## papers (16)

- [[avellaneda-2010-statistical-arbitrage]] — generalized pairs trading ในหุ้นสหรัฐ: hedge แต่ละหุ้นด้วย β จาก regression บน sector ETF หรือ PCA factors แล้วเทรด residual แบบ OU ด้วย s-score · หลังต้นทุน PCA Sharpe 1.44 (1997–2007) แต่เหลือ 0.9 ช่วง 2003–2007 · ไม่ได้เทียบ β hedge กับ spread 1:1 (status: ingested)
- [[barry-2025-graphrag-finance]] — BNP Paribas, Lingua Custodia และ Neo4j ทดสอบ RAG แบบ graph บน FinanceBench (150 คำถาม): แปลง chunk เป็น fact ด้วย LLM ทำให้ faithfulness สูงขึ้น 0.016–0.093 และใช้ token น้อยลงมาก · แต่วัดแค่ความสอดคล้องกับ context ไม่ได้วัดความถูกต้องของคำตอบ · ตัวเลข '6%' และ '734 เท่า' ใน abstract ตรวจกับตารางไม่ได้ตรงๆ (status: ingested)
- [[bastakoti-2026-graph-rag-sentiment]] — Graph-RAG สองขั้นบนข่าวหุ้นเทคโนโลยี 10 ตัว (graph 59 entity เส้น INFLUENCES ถ่วงด้วย FinBERT) เทียบ vector RAG: entity recall ดีขึ้น 0.064 (p < 0.001) คุณภาพคำตอบเท่าเดิม · คำตอบอ้างอิงสร้างด้วย LLM ตัวเดียวกับผู้ตอบ ไม่มีราคาหรือผลตอบแทน และไม่ได้อธิบายว่าเส้นระหว่างหุ้นสร้างอย่างไร (status: ingested)
- [[chen-2024-m3-embedding]] — โมเดลเดียวที่ให้ทั้ง dense, sparse และ multi-vector retrieval แล้วรวมคะแนนแบบถ่วงน้ำหนัก · บนเอกสารยาว sparse ชนะ dense ราว 10 คะแนน และ hybrid ดีที่สุด · น้ำหนัก hybrid เปลี่ยนตามงานโดยไม่บอกวิธีเลือก (status: ingested)
- [[edge-2024-graphrag]] — GraphRAG ใช้ LLM สร้าง knowledge graph จากเอกสาร แบ่ง community ด้วย Leiden แล้วสรุปเป็นชั้นเพื่อตอบคำถามระดับทั้งคลังข้อความ · ชนะ vector RAG ด้าน comprehensiveness 72–83% · ใช้ LLM ทุกขั้นรวมถึงการตัดสินผล ไม่มีคำตอบอ้างอิง (status: ingested)
- [[gabaix-2025-asset-embeddings]] — เสนอ asset embeddings จาก holdings ของกองทุน (PCA/recommender, Word2Vec, BERT) · อธิบาย relative valuation ได้ดีกว่า firm characteristics มาก แต่ comovement ต้องใช้มิติสูงจึงชนะ FF5+momentum · ไม่มีการทดสอบกลยุทธ์เทรดหรือ expected returns (status: ingested)
- [[guo-2025-lightrag]] — LightRAG สร้าง knowledge graph ด้วย LLM แบบไม่มี community แล้วค้นด้วย keyword สองระดับผ่าน vector DB · ชนะ RAG แบบ chunk 54–88% แต่ชนะ GraphRAG แค่ราว 50–55% ยกเว้นด้าน diversity · ถูกกว่า GraphRAG มากตอนค้นและตอนเพิ่มข้อมูล · ประเมินด้วย LLM ตัดสินไม่มีคำตอบอ้างอิง (status: ingested)
- [[han-2026-rag-vs-graphrag]] — เทียบ RAG กับ GraphRAG 4 แบบภายใต้ setting เดียวกัน · ไม่มีฝ่ายไหนชนะตลอด: RAG ดีกว่าในคำถามข้อเท็จจริงเชิงรายละเอียด GraphRAG ดีกว่าในคำถามหลายขั้น · LLM-as-a-judge มี position bias ที่ทำให้ผลกลับข้างได้ ซึ่งแย้งกับวิธีประเมินของ Edge et al. (status: ingested)
- [[kumar-2026-finreflectkg]] — benchmark ตรวจ hallucination ใน QA ที่ใช้ triplet จาก LLM บน 10-K ของ S&P 100 (755 ตัวอย่าง) · เมื่อใส่ triplet ที่ไม่ได้ตรวจ ตัวตรวจส่วนใหญ่แย่ลง (MCC ลด 34–84%) ยกเว้นแบบ embedding (9–13%) · ข้อผิดพลาดของ triplet ที่พบบ่อยที่สุดคือเวลาไม่ตรง · LLM judge เชื่อ triplet มากกว่าข้อความ (status: ingested)
- [[lee-2026-stock-kg-reasoning]] — graph หุ้นเกาหลี 2,879 บริษัท (2023–2025) ใน Neo4j สร้างจากข้อมูลโครงสร้าง (ราคา, PER/PBR, งบการเงิน, sector, คู่แข่ง) ไม่ใช้ LLM สร้าง graph · GPT-4.1 แปลงคำถามเป็น Cypher แล้วสรุปคำตอบ · มีแค่ case study สองกรณี ไม่มีการวัดผลเชิงปริมาณ และ query ตัวอย่างไม่ตรงกับที่เนื้อความบรรยาย (status: ingested)
- [[li-2025-finkario]] — LLM สร้าง knowledge graph จากบทวิเคราะห์หุ้นจีน (East Money, ส.ค. 2024 – ก.พ. 2025) แล้วใช้ RAG สองขั้นให้ LLM ทำนายขึ้น/ลงรายสัปดาห์ · backtest long-only ราว 6 เดือนได้ ARR 2.633 Sharpe 4.926 accuracy 0.581 · ไม่มีค่าธรรมเนียม ไม่มี significance test ผลกระจุกช่วง ก.พ. 2025 และ baseline บางตัวเป็นโมเดลที่ออกหลังช่วงทดสอบ (look-ahead) (status: ingested)
- [[luan-2021-sparse-dense]] — dense dual encoder (BERT) ขนาดคงที่จับการซ้อนของคำได้แย่ลงเมื่อเอกสารยาวขึ้น และบางงานแพ้ BM25 · เสนอ multi-vector encoder (ME-BERT) และ hybrid ที่รวมคะแนน sparse กับ dense ด้วยน้ำหนักเดียว ซึ่งดีที่สุดหรือเกือบดีที่สุดทุกงาน (status: ingested)
- [[mikolov-2013-phrases]] — ต่อยอด Skip-gram ด้วย negative sampling, subsampling คำที่พบบ่อย และการเรียน phrase · NEG ชนะ hierarchical softmax ใน word analogy แต่ HS + subsampling ดีที่สุดใน phrase analogy · ผู้เขียนเตือนว่า hyperparameter ที่ดีที่สุดขึ้นกับงาน (status: ingested)
- [[mikolov-2013-word2vec]] — paper ต้นทางของ Word2Vec: เสนอ CBOW และ Skip-gram ที่ตัด hidden layer ออกจึงฝึกบนข้อมูลหลายพันล้านคำได้ถูกกว่า NNLM · Skip-gram ดีที่สุดด้าน semantic · ฉบับนี้ใช้ hierarchical softmax ไม่มี negative sampling (status: ingested)
- [[rasmussen-2025-zep-graphiti]] — Zep/Graphiti เป็น knowledge graph แบบ bi-temporal สำหรับหน่วยความจำของ agent: ทุก fact มีเวลาที่เป็นจริง (valid/invalid) และเวลาที่ระบบรับรู้ (created/expired) และใช้ LLM ยกเลิก fact เก่าที่ขัดกับของใหม่ · LongMemEval ดีกว่าการใส่บทสนทนาเต็ม 8.4–11.0 จุด ใช้ context ราว 1.6k แทน 115k token · ผู้เขียนเป็นบริษัทเจ้าของผลิตภัณฑ์ (status: ingested)
- [[thakur-2021-beir]] — benchmark 18 ชุดข้อมูลสำหรับวัดการค้นเอกสารนอกโดเมนที่ฝึก · BM25 เป็น baseline ที่แข็ง dense หลายตัวแพ้ BM25 เฉลี่ย · ผลในโดเมนที่ฝึกไม่ได้บอกผลนอกโดเมน · ชุดประเมินที่สร้างด้วยวิธี lexical ลำเอียงไปทาง lexical (status: ingested)

## hypotheses (6)

- [[H-001]] — pairs trading ที่สร้าง spread ด้วย hedge ratio ที่ประมาณจากข้อมูล (Y − βX) ให้ผลสุทธิ out-of-sample ดีกว่า spread 1:1 หรือไม่ (status: idea · project: statarb-research)
- [[H-002]] — เลือกคู่หุ้นด้วย embedding จากการถือหุ้นร่วมใน 13F (Word2Vec หรือวิธีคล้ายกัน) ให้ pairs ที่ผลสุทธิ out-of-sample ดีกว่าคู่จาก baseline (รวม PCA แบบ RS-L-Min) หรือไม่ (status: idea · project: statarb-research)
- [[H-003]] — เลือกคู่หุ้นด้วยคะแนน hybrid ที่รวม dense embedding กับคะแนน sparse แบบ BM25 บนข้อมูลการถือหุ้น 13F ให้ผลสุทธิ out-of-sample ดีกว่า baseline ของโปรโตคอล v1 หรือไม่ (status: idea · project: statarb-research)
- [[H-004]] — เลือกคู่หุ้นจาก graph หุ้น–หุ้นที่สร้างจากข่าวและเอกสารบริษัทด้วยโมเดลเล็ก (เช่น GLiNER, FinBERT) ไม่ใช้ LLM ใหญ่ และกรองเอกสารตามวันเผยแพร่ ให้ผลสุทธิ out-of-sample ดีกว่า baseline ของโปรโตคอล v1 หรือไม่ · ขอบเขตกำหนด 2026-12-01 แยกจาก H-005 (graph 13F) (status: idea · project: statarb-research)
- [[H-005]] — เลือกคู่หุ้นจาก graph ผู้ยื่น–หุ้นของ 13F ที่เก็บ snapshot ทุกไตรมาสโดยไม่ใช้ LLM: นับเพื่อนบ้านร่วมแบบ LightRAG หรือดู community ร่วมจาก Leiden แบบ GraphRAG ให้ผลสุทธิ out-of-sample ดีกว่า baseline ของโปรโตคอล v1 หรือไม่ · ไม่มี look-ahead จาก LLM (status: idea · project: statarb-research)
- [[H-006]] — ถ้าจำนวนผู้ถือร่วมของคู่ที่เปิดสถานะอยู่ลดลงระหว่างสอง snapshot ของ 13F (ตามวันยื่น) การปิดสถานะเร็วขึ้นช่วยลด drawdown โดยไม่ลดผลตอบแทนสุทธิ out-of-sample มากเกินไปหรือไม่ · เป็นกฎปิดสถานะ ไม่ใช่วิธีเลือกคู่ (status: idea · project: statarb-research)
