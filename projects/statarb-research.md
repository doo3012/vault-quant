---
type: project
title: "Statistical Arbitrage"
status: active
summary: "วิจัย pairs trading / StatArb ในหุ้น: วิธีสร้าง spread (hedge ratio vs 1:1) และวิธีเลือกคู่สามวิธี (Word2Vec, hybrid dense+BM25, GraphRAG) บน 13F เทียบ baseline ภายใต้โปรโตคอลร่วม v1"
code_repo: "https://github.com/doo3012/statistical-arbitrage"
started: 2026-11-30
model: "claude-opus-5-5 · Gemini 4 Neon · Gemini 4 Carbon"
tags: [project]
created: 2026-11-30
---

# Statistical Arbitrage

ชื่อไฟล์ของหน้านี้คือค่าที่ใส่ใน field `project:` ของโน้ตอื่น (`statarb-research`) · โค้ดที่รันจริงอยู่ใน repo ตาม `code_repo`

## เป้าหมาย
ทดสอบว่าการตัดสินใจสองจุดในการสร้างกลยุทธ์ pairs trading มีผลต่อผลตอบแทนสุทธิ out-of-sample จริงหรือไม่
1. **สร้าง spread อย่างไร:** ใช้ hedge ratio ที่ประมาณจากข้อมูล หรือใช้ spread 1:1 (ดูข้อขัดแย้งใน [[statistical-arbitrage]])
2. **เลือกคู่อย่างไร:** ใช้ embedding จากข้อมูลการถือหุ้นของสถาบัน (13F) หรือใช้ baseline ที่ง่ายกว่า

## สถานะตอนนี้
- 2026-11-30: ingest เอกสารพื้นฐานแล้ว 3 ชิ้น · ตั้ง hypothesis สองข้อในสถานะ `idea` · ยังไม่มี experiment · repo โค้ด: doo3012/statistical-arbitrage
- 2026-12-01: เพิ่ม [[H-003]] และ [[H-004]] (idea) · ร่าง "โปรโตคอลเลือกคู่ v1" ให้ H-002, H-003, H-004 ใช้ร่วมกัน · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[guo-2025-lightrag]] เพิ่ม [[H-005]] (idea) และเพิ่มข้อกำหนดเรื่องช่วงความเชื่อมั่นในโปรโตคอล v1 ข้อ 9 · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[rasmussen-2025-zep-graphiti]] ตัดสินโปรโตคอล v1 ข้อ 2 ให้เก็บ 13F แบบ bi-temporal (ใช้วันยื่นจริง) และเพิ่ม [[H-006]] (idea) · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[bastakoti-2026-graph-rag-sentiment]] กำหนดขอบเขต [[H-004]] ใหม่ (graph จากข่าวและเอกสารด้วยโมเดลเล็ก) ให้ไม่ซ้อนกับ [[H-005]] · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[lee-2026-stock-kg-reasoning]] เพิ่ม "คู่แข่งตามรายงานนักวิเคราะห์" เป็น baseline ตัวเลือกในโปรโตคอล v1 ข้อ 8 (ยังไม่ตัดสิน รอแหล่งข้อมูล) · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[qureshi-2024-graphical-matching]] เพิ่ม [[H-007]] (idea) และตัดสินเพิ่มตัววัด concentration ในข้อ 9 กับ baseline ADF ตัวเลือกในข้อ 8 · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[jin-2023-correlation-clustering]] เพิ่ม [[H-008]] (idea) · ตัดสินให้ industry เป็น baseline บังคับในข้อ 8 และให้รายงาน turnover กับ break-even bps ในข้อ 9 · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[korniejczuk-2024-graph-clustering]] เพิ่ม [[H-009]] (idea) · ตัดสินให้รายงานกำไรกระจุกรายหุ้นในข้อ 9 และผูก universe ด้วยรหัสถาวรพร้อมตรวจความผิดปกติของราคาในข้อ 2–3 · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[saric-2024-preference-graph]] เพิ่ม [[H-010]] และ [[H-011]] (idea) · ตัดสินให้รายงานผลเมื่อเทรดที่ราคาเปิดวัน t+1 เป็น robustness check ในข้อ 9 · ยังไม่มี experiment
- 2026-12-01: หลัง ingest [[zhu-2026-graph-factor-statarb]] (ครบหมวด graph pair selection 6 ชิ้น) ตัดสินวิธีทดสอบนัยสำคัญในข้อ 9, บังคับ ablation แบบไม่มี graph ในข้อ 8 และขยายกติกา bi-temporal ในข้อ 2 · ยังไม่มี experiment
- 2026-12-02: ingest paper ด้าน hedge ratio และ state-space เพิ่ม 5 ชิ้น · เขียนสคริปต์ `scripts/test_h001_hedge_ratio.py` (พร้อม unit test กัน phantom mean reversion) และ **pre-register [[H-001]]** เป็นข้อแรกของโปรเจกต์ · รอส่งออกข้อมูล S&P 500 point-in-time จาก pipeline uSMART ลง `data/usmart_sp500/` เพื่อรัน experiment แรก
- 2026-12-03: ตรวจแหล่งข้อมูลฟรีสำหรับ universe และราคาของ [[H-001]] (Farrell, Wikipedia ย้อนหลัง, Tiingo) ด้วย `scripts/check_sp500_sources.py` · ผลอยู่ในข้อ 2 ของโปรโตคอล · ยังไม่ได้เลือกแหล่งราคา และยังไม่มีแหล่งฟรีที่ให้ delisting return · ยังไม่มี experiment
- 2026-12-03: เขียนสเปกข้อมูลที่ฝั่งโค้ดต้องส่งออกให้ [[H-001]] ([[h001-data-export-spec]]) · พบว่าข้อมูลต้องเริ่ม 2008-08 · ตัดสินครบแล้ว: เริ่ม 2008-08 (D-3) · total return (D-4) · sector ณ เวลานั้น (D-5) · ยังไม่มี experiment
- 2026-12-03: ตรวจไฟล์ราคานำร่องจากฝั่งโค้ด (uSmart `right=2`, 3 หุ้น) ด้วย `scripts/check_price_export.py` ผ่านทุกข้อ · เลือก uSmart `right=2` เป็นแหล่งราคาหุ้นที่ยังซื้อขาย · ยังขาดหุ้นที่ถูกถอด, CIK ของหุ้นที่ถูกถอด และ membership (ยังไม่ตัดสินว่าใครสร้าง) · ยังไม่มี experiment
- 2026-12-03: vault สร้าง membership ของ [[H-001]] เอง (850 asset, 894 spell, ทุก spell มี CIK) ด้วย `scripts/build_h001_membership.py` + `scripts/sec_name_to_cik.py` · รอผู้ใช้ยืนยันไฟล์ review 3 ไฟล์ และรอฝั่งโค้ดติด asset_id ให้ราคาตาม `membership_assets.csv` · ยังไม่มี experiment
- 2026-12-04: รับราคาชุดแรกจาก uSmart (165 หุ้น) · แก้ T, PANW และตัดแถวผิดบริษัทของ GEN, COHR ด้วย `scripts/fix_h001_prices.py` · ตรวจความผิดปกติด้วยเกณฑ์ที่ล็อกไว้แล้วไม่พบจุดอื่นที่ต้องแก้ · **ยังรัน trial แรกไม่ได้**: มีราคาแค่ 153 จาก 850 asset ใน membership และ asset_id ของราคายังไม่ตรงกับ membership · รายการงานที่ฝั่งโค้ดต้องทำต่อ: [[h001-code-side-next-steps]]

## งานของโปรเจกต์นี้
**idea**
- [[H-002]] เลือกคู่ด้วย embedding ของการถือหุ้นร่วม (Word2Vec หรือวิธีคล้ายกัน) ดีกว่า baseline หรือไม่
- [[H-003]] เลือกคู่ด้วย hybrid dense + sparse (BM25) บน 13F ดีกว่า baseline หรือไม่
- [[H-004]] เลือกคู่จาก graph หุ้น–หุ้นที่สร้างจากข่าวและเอกสารบริษัทด้วยโมเดลเล็ก (ไม่ใช้ LLM ใหญ่) ดีกว่า baseline หรือไม่
- [[H-005]] เลือกคู่จาก graph 13F ล้วนไม่ใช้ LLM (เพื่อนบ้านร่วม vs community ร่วม) ดีกว่า baseline หรือไม่
- [[H-006]] ปิดสถานะเร็วขึ้นเมื่อจำนวนผู้ถือร่วมของคู่ลดลงระหว่างสอง snapshot ของ 13F ช่วยลด drawdown หรือไม่
- [[H-007]] ขั้นจับคู่ด้วย maximum weight matching (หุ้นละคู่เดียว) ดีกว่า mutual top-K หรือไม่ ใช้คะแนนคู่ชุดเดิม
- [[H-008]] เทรดหุ้นเทียบค่าเฉลี่ยกลุ่มจาก community ของ 13F ดีกว่ากลุ่มตาม industry หรือไม่ (หน่วยการเทรดเป็นกลุ่ม ไม่ใช่คู่)
- [[H-009]] กรองสัญญาณของคู่ด้วย classifier ที่ฝึกบน in-sample ช่วยลด turnover และเพิ่มผลสุทธิหรือไม่
- [[H-010]] รวมสัญญาณของคู่เป็นคะแนนรายหุ้น (potential method / เฉลี่ย vote) ดีกว่าเทรดสองขาของทุกคู่หรือไม่
- [[H-011]] ถือสถานะจนสัญญาณกลับเครื่องหมาย ลด turnover โดยไม่เสียผลสุทธิหรือไม่ (กฎปิดสถานะ)

**preregistered / testing / promoted / rejected**
- [[H-001]] (`preregistered` 2026-12-02 · `scripts/test_h001_hedge_ratio.py`) — เทียบ `static_ret_ols` และ `rolling_ret_ols_60d` (คง gross exposure + leg P&L) กับ baseline `ew_1to1` บนคู่ S&P 500 point-in-time ใน GICS sector เดียวกัน (IS `2010-01..2018-12`, OOS `2019-01..2025-12`) · รอข้อมูลจาก pipeline uSMART

## โปรโตคอลเลือกคู่ v1 (ร่าง ยังไม่ใช่ pre-registration)
ร่าง 2026-12-01 · ใช้ร่วมกันโดย [[H-002]] (Word2Vec) · [[H-003]] (hybrid dense + BM25) · [[H-004]] (graph จากข่าว/เอกสาร โมเดลเล็ก) · [[H-005]] (graph 13F ไม่ใช้ LLM) · [[H-006]] (กฎปิดสถานะ ใช้ขั้น 2 และ 6) · [[H-007]] (ขั้นจับคู่ ใช้ขั้น 5) · [[H-008]] (เทรดเป็นกลุ่ม ใช้ขั้น 2, 7–10 แต่เขียนขั้น 6 เอง) · [[H-009]] (เพิ่มขั้นกรองสัญญาณหลังข้อ 6) · [[H-010]] (เปลี่ยนการแปลงสัญญาณเป็นพอร์ตในข้อ 6) · [[H-011]] (เปลี่ยนกฎปิดในข้อ 6)

**วิธีใช้:** เมื่อ hypothesis ใด pre-register ให้คัดค่าที่ใช้จริงจากโปรโตคอลนี้ลงส่วน Pre-registration ของ hypothesis นั้น พร้อมระบุ "โปรโตคอล v1" และ commit hash ของสคริปต์ทดสอบ
หลังมี experiment แรกภายใต้ v1 แล้ว ห้ามแก้ v1 ถ้าต้องเปลี่ยนกติกาให้ออกเป็น v2 และนับ trial ต่อไป

### 1. คำถามร่วม
เมื่อทุกขั้นอื่นเหมือนกันหมด วิธีเลือกคู่แต่ละวิธีให้คู่ที่ทำผลตอบแทนสุทธิ out-of-sample ได้ดีกว่า baseline หรือไม่
ทุก hypothesis เทียบกับ baseline ชุดเดียวกัน ไม่เทียบกันเอง เพื่อไม่ให้ข้อสรุปขึ้นกับลำดับที่รัน

### 2. ข้อมูล
| รายการ | สถานะ | ค่า / ตัวเลือก |
|---|---|---|
| holdings | ตัดสินแล้ว 2026-12-01 | SEC Form 13F ระดับผู้ยื่น · field: CIK, CUSIP, VALUE ([[popquants-statistical-arbitrage-workshop-2026]] p. 70–71) |
| วันเริ่มใช้ข้อมูลแต่ละงวด | ตัดสินแล้ว 2026-12-01 | ใช้วันยื่นจริงของแต่ละฉบับ (แกน T′) ไม่ใช้ quarter-end + 46 วันของ workshop ([[popquants-statistical-arbitrage-workshop-2026]] p. 79) · ข้อมูล ณ วันตัดสินใจ d ใช้เฉพาะแถวที่วันยื่น ≤ d |
| 13F ที่ยื่นแก้ไขย้อนหลัง (amendment) | ตัดสินแล้ว 2026-12-01 | เพิ่มเป็นแถวใหม่พร้อมวันยื่นของฉบับแก้ไขเอง ไม่เขียนทับฉบับเดิม · ฉบับแก้ไขมีผลตั้งแต่วันยื่นของมันเท่านั้น (ดู [[look-ahead-bias]]) |
| รูปแบบการเก็บ | ตัดสินแล้ว 2026-12-01 | ตาราง bi-temporal ตามแนว Graphiti ([[rasmussen-2025-zep-graphiti]] p. 2–3): แต่ละแถวคือ (ผู้ยื่น, หุ้น, มูลค่า) พร้อมวันสิ้นงวด (แกน T) และวันยื่น (แกน T′) · embedding, graph และ co-holdings ทุกวิธีสร้างจาก view ณ วัน d ของตารางนี้ · ไม่ใช้ LLM ในขั้นนี้ |
| ข้อมูลรายงวดอื่นนอกจาก 13F | ตัดสินแล้ว 2026-12-01 | ข้อมูลที่เผยแพร่เป็นงวด (เช่น macro, งบการเงิน, รายงานนักวิเคราะห์) ถ้าจะใช้ในอนาคต ต้องเก็บแบบ bi-temporal เหมือน 13F: วันที่ข้อมูลอ้างถึง (แกน T) และวันเผยแพร่ของข้อมูลรุ่นนั้น (แกน T′) · ใช้เฉพาะรุ่นที่เผยแพร่แล้ว ณ วันตัดสินใจ ฉบับแก้ไขเป็นแถวใหม่ · เหตุผล: [[zhu-2026-graph-factor-statarb]] ใช้ macro รายเดือน "ณ วันเดียวกัน" โดยไม่บอกวันเผยแพร่หรือรุ่นข้อมูล (WP p. 10–12) |
| ราคาปรับ corporate actions | ยังเปิด (ตรวจแหล่งฟรีแล้ว 2026-12-03) | แหล่งข้อมูลยังไม่ได้เลือก · ผลตรวจรายชื่อ S&P 500 ของ Farrell, Wikipedia ย้อนหลัง และ Tiingo อยู่ใน "ผลตรวจแหล่งข้อมูลฟรี" ใต้ตารางนี้ · ยังไม่มีแหล่งฟรีที่ให้ delisting return |
| รหัสหุ้น | ตัดสินแล้ว 2026-12-01 | ผูกทุกตารางด้วยรหัสที่ไม่เปลี่ยนตามเวลา (CUSIP ซึ่ง 13F มีอยู่แล้ว หรือรหัสถาวรของแหล่งราคา) ไม่ใช้ ticker เป็นกุญแจ · การแปลงรหัสเป็น ticker ต้องใช้ตารางที่มีช่วงวันที่ เพราะ ticker อาจเปลี่ยนเจ้าของ · เหตุผล: กำไรส่วนใหญ่ใน [[korniejczuk-2024-graph-clustering]] มาจาก ticker ที่ผู้เขียนบรรยายว่า volume ต่ำ (p. 20) ซึ่งอาจเป็นราคาของบริษัทอื่น (claim 15) |
| ตรวจความผิดปกติของราคา | ตัดสินแล้ว 2026-12-01 | ก่อนรัน experiment แรก ตรวจทุกหุ้นใน universe ช่วงที่เป็นสมาชิก: ราคาหรือ volume ที่ไม่เข้ากับขนาดบริษัท · ผลตอบแทนรายวันสุดโต่ง · ช่วงข้อมูลขาด · ตัดสินจากราคาและ volume เท่านั้น ไม่ใช้ผลตอบแทนของกลยุทธ์ จึงไม่นับเป็น trial · บันทึกรายการหุ้นที่ตัดหรือแก้พร้อมเหตุผลก่อนเห็นผล |

#### ผลตรวจแหล่งข้อมูลฟรี (2026-12-03)
ตรวจเพื่อเลือกแหล่ง `membership` และ `prices` ของ [[H-001]] · ตัวเลขทุกตัวมาจาก `uv run python scripts/check_sp500_sources.py all`
(ช่วง 2009-01-01..2025-12-31 · repo `fja05680/sp500` commit `a2430f2af0c7` · Tiingo `supported_tickers.zip` ดาวน์โหลด 2026-12-03 sha256 `76672c59785d5a9c…`)
ไฟล์ที่ดาวน์โหลดอยู่ใน `data/source_checks/` (gitignored) · ไม่ได้ดึงราคาหรือใช้ผลกลยุทธ์ จึงไม่นับเป็น trial

**รายชื่อ point-in-time ของ Farrell (`fja05680/sp500`)**
- fact (README ของ repo): ข้อมูลปี 1996–2019 มาจากไฟล์ของ Andreas Clenow ที่แถมกับหนังสือ *Trading Evolved* · ตั้งแต่ 2019 ผู้ดูแลอัปเดตเองจาก Wikipedia และการค้นข่าว
  · README บอกเองว่าใช้ ticker เป็นกุญแจ ไม่ผูกกับบริษัท และแนะนำให้ซื้อข้อมูลราคาที่มีหุ้นที่ delist แล้ว
- fact (สคริปต์): ช่วงสมาชิกที่ทับช่วง 2009–2025 มี 877 ช่วง จาก 853 tickers · ออกจากดัชนีก่อนสิ้นปี 2025 จำนวน 374 ช่วง · 24 tickers มีมากกว่าหนึ่งช่วง
  · สมาชิกต่อวัน 496–507 ตัว (median 499) · ไฟล์ start/end กับไฟล์ point-in-time ตรงกันทุกสิ้นปี 2009–2025
  · 365 tickers ในช่วงนี้ไม่อยู่ใน `sp500.csv` ปัจจุบัน จึงไม่มี GICS sector หรือ CIK จากไฟล์ของ repo
- interpretation (เรา): in-sample 2010–2018 มาจาก Clenow จึงเทียบกับ Wikipedia ได้แบบอิสระ แต่ out-of-sample 2019–2025 สร้างจาก Wikipedia เอง การเทียบกับ Wikipedia ช่วงนั้นไม่อิสระ
- interpretation (เรา): 24 tickers ที่มีหลายช่วงปนกันระหว่างบริษัทเดิมที่กลับเข้าดัชนีกับ ticker ที่เปลี่ยนเจ้าของ ต้องแยกทีละตัวด้วยรหัสถาวรก่อนสร้าง `asset_id`

**Wikipedia "List of S&P 500 companies" ย้อนหลัง (MediaWiki API)**
- fact (สคริปต์): ตารางแรกมีคอลัมน์ GICS Sector ทุก revision ที่ตรวจ (กลางปี 2009, 2011, …, 2019) · หัวตารางไม่มีคอลัมน์ CIK ใน revision ปี 2009–2013 และมีตั้งแต่ revision ปี 2015
  · revision ปี 2009 ลิงก์ไป SEC ด้วย ticker (`CIK=ABT`) ไม่ใช่เลข CIK
- interpretation (เรา): ใช้ Wikipedia เป็นแหล่ง sector ย้อนหลังได้ แต่เป็นค่าที่อาสาสมัครพิมพ์ไว้ ไม่ใช่ข้อมูล GICS ทางการ · CIK ช่วง 2009–2014 ต้องหาจากแหล่งอื่น เช่น SEC EDGAR

**Tiingo (free tier)**
- fact (หน้า pricing ของ Tiingo อ่านเมื่อ 2026-12-03): Starter $0 จำกัด 500 unique symbols/เดือน · 50 requests/ชั่วโมง · 1,000 requests/วัน · 1 GB/เดือน
  · license "Internal Use Only" ห้ามแสดงหรือแชร์ข้อมูลกับคนอื่น · เอกสารไม่ได้บอกว่ามีหุ้นที่ delist แล้วหรือไม่
- fact (สคริปต์ เทียบด้วย ticker และช่วงวันที่อย่างเดียว ยังไม่ได้ดึงราคา): จาก 374 ช่วงที่ออกจากดัชนี ช่วงวันที่ของ Tiingo ครอบช่วงสมาชิก 267 ช่วง · ไม่พบ ticker 60 ช่วง · พบ ticker แต่ช่วงวันที่ไม่ครอบ 47 ช่วง
- fact (สคริปต์): ticker `EP` ใน Tiingo เริ่มปี 2011 บน AMEX ไม่มีแถวที่ครอบช่วงสมาชิกของ `EP` ในรายชื่อ S&P 500 · ถ้าดึงตาม ticker จะได้ราคาของอีกบริษัท ตรงกับความเสี่ยงที่สงสัยใน [[korniejczuk-2024-graph-clustering]] (claim 15)
- open question: 60 ช่วงที่ไม่พบ ticker มีกี่ช่วงที่เป็นบริษัทเดิมซึ่งเปลี่ยน ticker (Tiingo อาจเก็บไว้ใต้ ticker ใหม่) ต้องตรวจด้วยชื่อเดิมใน SEC EDGAR ก่อนนับว่าขาด
- open question: uSMART มีราคาของหุ้นที่ออกจากดัชนีกี่ตัว จำนวนที่ต้องเติมจาก Tiingo จึงยังไม่รู้

**สิ่งที่ยังไม่มีแหล่งฟรีให้**
- delisting return (`delist_ret`) · universe ที่ pre-register ใน [[H-001]] เขียนว่า "รวม delisting return" · บันทึกเป็น deviation D-1 ใน [[H-001]] แล้ว 2026-12-03 (สคริปต์นับ delisting return เป็น 0 ที่ราคาปิดวันสุดท้ายที่มีข้อมูล)
- interpretation (เรา): bias นี้เข้าข้างกลยุทธ์ เพราะ pairs trading ซื้อขาที่ราคาตก การเทียบระหว่าง variants อาจหักล้างกันได้บางส่วน แต่ kill criteria ข้อ (3) ของ [[H-001]] (`net_sharpe <= 0`) เป็นค่าสัมบูรณ์จึงได้รับผลเต็ม

### 3. Universe
ยังเปิด · ต้องกำหนดก่อนเห็นผลและใช้ชุดเดียวทุกวิธี
- ตัวเลือก: หุ้นที่มีผู้ถืออย่างน้อย 20 ราย และผู้ยื่นที่ถืออย่างน้อย 20 หุ้น ตัด micro / nano cap ([[gabaix-2025-asset-embeddings]] WP p. 22) · หรือ market cap > 1 พันล้าน USD ณ วันเทรด ([[avellaneda-2010-statistical-arbitrage]] p. 4)
- ต้องกว้างกว่า universe 4 หุ้นของโค้ดสอน ([[popquants-13f-word2vec-strategy3-2026]] p. 18)
- ตัวเลือกรายชื่อ point-in-time: รายชื่อ S&P 500 ในอดีตจาก GitHub ของ Farrell ที่ [[korniejczuk-2024-graph-clustering]] ใช้ (p. 5) · ถ้าใช้ ต้องแปลงเป็นรหัสถาวรตามข้อ 2 และตรวจกับแหล่งอื่น
  · ตรวจแล้ว 2026-12-03 (ข้อ 2 "ผลตรวจแหล่งข้อมูลฟรี"): ช่วงปี 1996–2019 มาจากไฟล์ของ Clenow ส่วนตั้งแต่ปี 2019 มาจาก Wikipedia · ใช้ ticker เป็นกุญแจ

### 4. ช่วงเวลา
ยังเปิด · กติกาที่ตัดสินแล้ว:
- ใช้ in-sample เท่านั้นในการเลือก hyperparameter, λ ของ hybrid และค่าเกณฑ์ของสัญญาณ ช่วง out-of-sample ห้ามแตะจนกว่าจะรันครั้งสุดท้าย
- ฝึก embedding ใหม่ทุกงวด 13F ตามข้อมูลที่เผยแพร่แล้ว ([[popquants-statistical-arbitrage-workshop-2026]] p. 79)
- เหตุผล: ผลในข้อมูลที่ใช้ฝึกไม่ได้บอกผลนอกตัวอย่าง ([[thakur-2021-beir]] p. 6) และ backtest ที่เลือก cutoff ในช่วงทดสอบให้ผลดีเกินจริง ([[avellaneda-2010-statistical-arbitrage]] p. 20)

### 5. ขั้นเลือกคู่ (ต่างกันเฉพาะส่วนนี้)
| รายการ | สถานะ | ค่า |
|---|---|---|
| ขนาด embedding | ยังเปิด | ทุกวิธีที่เป็นเวกเตอร์ใช้ขนาดเท่ากัน |
| similarity function | ร่าง | cosine ตาม workshop ([[popquants-statistical-arbitrage-workshop-2026]] p. 86) และ [[gabaix-2025-asset-embeddings]] (WP p. 36) · เปลี่ยนเป็น dot product ได้แต่ต้องใช้ตัวเดียวกันทุกวิธี เพราะเปลี่ยนผลได้มาก ([[thakur-2021-beir]] p. 21) |
| การจับคู่ | ร่าง | mutual top-K ([[popquants-statistical-arbitrage-workshop-2026]] p. 89) โดยใช้ K เดียวกันทุกวิธี · ค่า K ยังเปิด |
| hyperparameter ของแต่ละวิธี | ยังเปิด | ระบุชุดค่าใน pre-registration ของแต่ละ hypothesis · ทุกชุดที่ลองนับเป็น trial ([[mikolov-2013-phrases]] p. 8) |
| น้ำหนัก hybrid (H-003) | ยังเปิด | เลือกบน in-sample หรือกำหนดคงที่ล่วงหน้า ([[chen-2024-m3-embedding]] p. 2323–2325) |

### 6. ขั้นสัญญาณและพอร์ต (เหมือนกันทุกวิธี)
| รายการ | สถานะ | ค่า |
|---|---|---|
| spread | ร่าง | log price spread 1:1 ([[popquants-statistical-arbitrage-workshop-2026]] p. 50) · ถ้า [[H-001]] พบว่า β ดีกว่า ให้ออก v2 ไม่แก้ v1 |
| z-score | ร่าง | rolling 60 วัน เลื่อนสถิติด้วย shift(1) ([[popquants-13f-word2vec-strategy3-2026]] p. 9, 17) · window 60 วันเท่ากับ [[avellaneda-2010-statistical-arbitrage]] (p. 4) |
| เกณฑ์เปิด / ปิด | ยังเปิด | ตัวเลือก: เปิดที่ s-score ±1.25 ปิดที่ 0.75 / −0.50 ([[avellaneda-2010-statistical-arbitrage]] p. 20) · หรือค่าตัวอย่าง ±2 ใน workshop ซึ่งผู้สอนบอกเองว่าเป็นค่าสอน ([[popquants-statistical-arbitrage-workshop-2026]] p. 52) |
| เวลาเทรด | ตัดสินแล้ว (เพิ่ม robustness check ราคาเปิด t+1 ในข้อ 9 วันที่ 2026-12-01) | ตัดสินใจที่ราคาปิดวัน t ถือสถานะรับผลตอบแทนวัน t+1 ([[popquants-13f-word2vec-strategy3-2026]] p. 17) · ไม่เทรดที่ราคาปิดวันเดียวกับสัญญาณแบบ [[avellaneda-2010-statistical-arbitrage]] (p. 22) |
| น้ำหนักพอร์ต | ร่าง | dollar-neutral น้ำหนักเท่ากันทุกคู่ที่เปิดอยู่ · ไม่ใช้กฎ long 1 short 1 ของโค้ดสอนเพราะกระจุกเกินไป ([[popquants-13f-word2vec-strategy3-2026]] p. 5, 13) |

### 7. ต้นทุน
- ร่าง: 5 bps × turnover ([[popquants-statistical-arbitrage-workshop-2026]] p. 61 · [[avellaneda-2010-statistical-arbitrage]] p. 22 ใช้ 5 bps ต่อการเทรด)
- ยังเปิด: สมมติฐานค่ายืมหุ้นสำหรับขา short ซึ่งทั้ง workshop และ [[avellaneda-2010-statistical-arbitrage]] ยังไม่ได้รวม ([[popquants-statistical-arbitrage-workshop-2026]] p. 61 · [[popquants-13f-word2vec-strategy3-2026]] p. 17)

### 8. Baseline (รันครั้งเดียวต่อ version ของโปรโตคอล)
- **RS-L-Min** (PCA บน log dollar holdings แทนตำแหน่งที่ไม่ได้ถือด้วยค่าที่เล็กที่สุดของผู้ยื่น) เป็น baseline หลัก ([[gabaix-2025-asset-embeddings]] WP p. 11–12)
- **ablation แบบไม่มี graph** (ตัดสินแล้ว 2026-12-01 บังคับสำหรับ hypothesis ที่ใช้ graph: [[H-004]], [[H-005]], [[H-008]]): รันซ้ำด้วยทุกอย่างเหมือนเดิมแต่ตัดข้อมูลจาก graph ออก (เช่นใช้เฉพาะคุณสมบัติของหุ้นตัวเอง หรือ graph ที่มีแต่เส้นไปหาตัวเอง) · นิยามของ ablation ของแต่ละ hypothesis เขียนใน pre-registration · นับเป็น trial หนึ่งครั้งต่อ hypothesis
  เหตุผล: [[zhu-2026-graph-factor-statarb]] แยกผลของ graph ด้วย identity graph ได้ Sharpe +0.19 แต่ตัวโมเดลที่ไม่มี graph ก็ชนะทุก baseline แล้ว (WP p. 13) · ถ้าไม่มี ablation จะแยกไม่ได้ว่าผลมาจาก graph หรือจากส่วนอื่นของวิธี
- **placebo** เวกเตอร์สุ่มขนาดเดียวกัน ([[gabaix-2025-asset-embeddings]] WP p. 24) ใช้ตรวจว่ากลไกทั้งระบบไม่ได้ทำกำไรจากการจับคู่แบบสุ่ม
- **industry** (ตัดสินแล้ว 2026-12-01 เป็น baseline บังคับคู่กับ RS-L-Min): คู่ใน industry เดียวกันสำหรับ hypothesis แบบคู่ · กลุ่มตาม industry สำหรับ hypothesis แบบกลุ่ม ([[H-008]]) · ใช้ industry ที่รู้ได้ ณ วันตัดสินใจ
  เหตุผล: กลุ่มตาม Fama–French 12 industry ได้ Sharpe 1.08 ใกล้กับ clustering จาก correlation (0.85–1.11) และผลตอบแทน correlation กัน 0.72–0.75 ([[jin-2023-correlation-clustering]] WP p. 13, 16) วิธีใหม่จึงต้องชนะ industry ไม่ใช่แค่ RS-L-Min · แหล่งข้อมูลและระดับ industry ยังเปิด (ข้อ 12)
- ตัวเลือกเพิ่ม (ยังไม่ตัดสิน): co-holdings โดยตรง · คู่แข่งตามรายงานนักวิเคราะห์ (แนวเดียวกับเส้น COMPETES_WITH จากรายงาน Company Wise ใน [[lee-2026-stock-kg-reasoning]] pdf p. 2)
  · คู่แข่งตามรายงานนักวิเคราะห์ใช้ได้ก็ต่อเมื่อมีแหล่งข้อมูลหุ้นสหรัฐที่มีย้อนหลังพร้อมวันที่ของรายงาน และใช้เฉพาะรายงานที่เผยแพร่ก่อนวันตัดสินใจ (ข้อ 2) · paper ต้นทางไม่มีวันที่ของเส้น (pdf p. 3) และ vault ยังไม่มี source ยืนยันแหล่งข้อมูลแบบนี้
- ตัวเลือกเพิ่ม 2026-12-01 (ยังไม่ตัดสินว่าจะใช้): **คู่จากราคาล้วน** ให้คะแนนคู่ด้วย ADF t-statistic ของ residual จาก regression log ราคา แล้วจับคู่ด้วยขั้นเดียวกับวิธีอื่นในข้อ 5 ([[qureshi-2024-graphical-matching]] p. 13–14, 18)
  · ใช้ตอบว่าข้อมูล 13F หรือข่าวเพิ่มอะไรเหนือความสัมพันธ์ของราคา · regression ใช้เฉพาะราคาก่อนวันเลือกคู่ · ADF บนคู่หลักแสนคู่ให้ false positive มาก (p. 10) จึงใช้เป็นคะแนนจัดอันดับ ไม่ใช่เกณฑ์ผ่าน/ไม่ผ่าน
  · ผลของ paper (ช่วงเดียว ไม่มี out-of-sample ต้นทุน 1% ต่อปี) ใช้เทียบกับ baseline นี้ไม่ได้ ต้องรันใหม่ภายใต้ข้อ 4, 7 และ 9
- experiment ของ baseline ลิงก์กับ hypothesis แรกที่ pre-register และ hypothesis อื่นอ้าง id ของ experiment นั้น

### 9. ตัววัดผล
- ร่าง: ตัววัดหลักคือ Sharpe สุทธิ out-of-sample ของวิธีลบด้วยของ baseline · ตัววัดรอง: ผลตอบแทนสุทธิ, max drawdown, สัดส่วนคู่ที่ spread กลับสู่ค่าเฉลี่ยในช่วง out-of-sample
- ไม่ใช้การเทียบกับ "คู่ที่ถูก" ที่นิยามด้วย industry หรือ co-holdings เป็นตัววัดหลัก เพราะชุดประเมินที่สร้างด้วยวิธีหนึ่งจะลำเอียงไปทางวิธีนั้น ([[thakur-2021-beir]] p. 8–9)
- ตัดสินแล้ว 2026-12-01: ทุกการเทียบวิธีกับ baseline ต้องรายงานช่วงความเชื่อมั่นหรือผลทดสอบนัยสำคัญของตัววัดหลัก ห้ามสรุปว่าวิธีดีกว่าจากส่วนต่างที่ไม่ได้ทดสอบ
  เหตุผล: [[guo-2025-lightrag]] สรุปว่าเหนือกว่า GraphRAG "อย่างสม่ำเสมอ" จาก win rate 49.6–54.8% โดยไม่มี significance test (p. 10751) และส่วนต่างนี้อยู่ในช่วงที่ความบังเอิญอธิบายได้ (claim 10 ของ source note)
  · วิธีคำนวณ (ตัดสินแล้ว 2026-12-01): ทดสอบผลต่าง Sharpe สุทธิ out-of-sample ระหว่างวิธีกับ baseline ด้วย HAC delta method (Ledoit & Wolf 2008 อ้างผ่าน [[zhu-2026-graph-factor-statarb]]) และ studentized circular block bootstrap ตามแบบของ [[zhu-2026-graph-factor-statarb]] (WP p. 15 Table 4) · รายงาน p-value ของทั้งสองวิธีคู่กัน · จำนวนรอบ bootstrap และขนาด block กำหนดในสคริปต์ก่อน experiment แรก และใช้ค่าเดียวกันทุก hypothesis
- ตัดสินแล้ว 2026-12-01: ทุก experiment รายงาน **turnover** และผลตอบแทน / Sharpe ทั้งก่อนและหลังต้นทุน คู่กับ **break-even bps** (ต้นทุนต่อหน่วย turnover ที่ทำให้ผลตอบแทนสุทธิเป็นศูนย์) · คำนวณด้วยสคริปต์ ไม่ใช่ประมาณ
  เหตุผล: [[jin-2023-correlation-clustering]] ไม่หักต้นทุนเลยแม้จัดพอร์ตใหม่ทุก 3 วัน (WP p. 6, 9, 13) และ [[qureshi-2024-graphical-matching]] ใช้ 1% ต่อปีต่อหุ้นซึ่งไม่ผูกกับ turnover (p. 18) · break-even bps ทำให้เทียบกับงานที่สมมติต้นทุนต่างกันได้ และบอกว่าผลไวต่อสมมติฐาน 5 bps ในข้อ 7 แค่ไหน · เป็นตัวเลขจากการรันเดียวกัน จึงไม่นับเป็น trial เพิ่ม
- ตัดสินแล้ว 2026-12-01: ทุก experiment รายงานผลอีกชุดเป็น **robustness check ด้านเวลาเทรด**: ส่งคำสั่งที่ราคาเปิดวัน t+1 แทนราคาปิดวัน t (ข้อ 6) โดยใช้ config และสัญญาณเดิมทุกอย่าง · ผลหลักยังเป็นแบบราคาปิดตามข้อ 6 · ห้ามใช้ผลชุดนี้เลือก config
  เหตุผล: [[saric-2024-preference-graph]] ส่งคำสั่งที่ราคาเปิดวันถัดไปเพื่อให้สมจริง (WP p. 8) และ workshop รายงานจากบทความ Triangulated ว่า alpha ลดราวครึ่งเมื่อเลื่อนการเทรดหนึ่งวัน ([[popquants-statistical-arbitrage-workshop-2026]] p. 36 · เราอ้างผ่านสไลด์) · ส่วนต่างระหว่างสองชุดบอกว่าผลขึ้นกับการได้ราคาปิดแค่ไหน · เป็นการรายงานซ้ำของ config ที่ pre-register แล้ว ไม่ใช่การเลือก จึงไม่นับเป็น trial เพิ่ม
- ตัดสินแล้ว 2026-12-01: ทุก experiment รายงาน **กำไรกระจุกรายหุ้น** เป็นตัววินิจฉัย: (ก) สัดส่วนกำไรสุทธิจากหุ้น 5 ตัวที่ทำกำไรมากที่สุด (ข) ผลเมื่อตัดหุ้นที่ทำกำไรสูงสุดหนึ่งตัวออกจากผลรันเดิม · ไม่ใช้ผลนี้ตัดหุ้นออกจาก universe หลังเห็นผล
  เหตุผล: [[korniejczuk-2024-graph-clustering]] ได้ ARC 49.33% แต่เหลือ 10.73% เมื่อตัดหุ้นสองตัว (p. 26 Table 14) · คำนวณจากผลรันเดิมจึงไม่นับเป็น trial · ต่างจาก concentration ด้านล่างที่วัดโครงสร้างคู่ ตัวนี้วัดว่ากำไรมาจากไหน
- ตัดสินแล้ว 2026-12-01: ทุก experiment รายงาน **concentration** ของพอร์ตคู่ในแต่ละงวดเลือกคู่ เป็นตัววินิจฉัย ไม่ใช่เกณฑ์ตัดสิน: (ก) จำนวนคู่สูงสุดที่หุ้นตัวเดียวอยู่ (max degree ของ graph พอร์ต) (ข) จำนวนคู่ของคู่ที่ใช้หุ้นร่วมกัน · รายงานเป็น median และค่าสูงสุดข้ามงวด
  เหตุผล: [[qureshi-2024-graphical-matching]] พบว่าการเลือกคู่ตามคะแนนทำให้หุ้นกระจุก (median 1,748 คู่ของคู่ที่ใช้หุ้นร่วม เทียบ 249.5 ถ้าสุ่ม p. 11–12 · concentration เฉลี่ย 10.2 เกิน 100 ได้ p. 24) ซึ่ง Sharpe อย่างเดียวไม่บอก · คำนวณจากรายชื่อคู่ ไม่ใช้ผลตอบแทน จึงไม่นับเป็น trial
- kill criteria กำหนดใน pre-registration ของแต่ละ hypothesis

### 10. งบ trial
- ยังเปิด: จำนวน trial สูงสุดต่อ hypothesis
- ตัดสินแล้ว: ทุกการรันนับเป็น trial รวมทั้ง vault (กติกา pack quant ข้อ 3) รวมถึงการเปลี่ยน hyperparameter, seed, λ และค่าเกณฑ์

### 11. สคริปต์
- `scripts/test_pair_selection.py --method {word2vec | rsl_min | hybrid | graph | placebo | adf}` (`adf` = baseline ตัวเลือกจากราคาล้วนในข้อ 8) ในวอลต์ (ยังไม่ได้เขียน) ใช้กฎขั้น 5–9 ร่วมกันทุกวิธี
- ตัวดึงและเตรียมข้อมูล 13F กับราคาอยู่ใน repo โค้ด (`code_repo`)
- `scripts/check_sp500_sources.py {membership | wikipedia | tiingo | all}` ตรวจแหล่งรายชื่อและราคาฟรีแบบอ่านอย่างเดียว พิมพ์ commit และ sha256 ของ input ทุกครั้ง (เพิ่ม 2026-12-03 · ไม่นับเป็น trial)
- `scripts/check_price_anomalies.py` ตรวจราคาและ volume ตามข้อ 2 ก่อน experiment แรก อ่าน data contract เดียวกับ `test_h001_hedge_ratio.py` ตรวจเฉพาะช่วงเดือนที่เป็นสมาชิก −12/+6 เดือน
  เขียนรายการลง `anomaly_report.csv` ข้างข้อมูล (gitignored) และพิมพ์สรุป ค่าเกณฑ์ และ sha256 ของ input · ไม่ตัดหุ้นเอง ไม่ใช้ผลกลยุทธ์ จึงไม่นับเป็น trial · `--self-test` ฝังความผิดปกติ 10 แบบในข้อมูลจำลองแล้วตรวจว่าเจอครบ (เพิ่ม 2026-12-03)
  · ค่าเกณฑ์ (ยืนยันตามค่าเริ่มต้นของสคริปต์ที่ commit `f9bec81` เมื่อ 2026-12-03): ผลตอบแทนรายวัน ≥ 50% · spike ≥ 25% แล้วกลับ ≥ 20% วันถัดไป · ช่องว่าง ≥ 5 วันทำการ · ราคาเดิมซ้ำ ≥ 5 วัน · volume เป็นศูนย์ ≥ 5 วัน · dollar volume ต่ำกว่า 1% ของ median สมาชิกเดือนเดียวกัน ≥ 3 เดือน
  · รันด้วยค่าเริ่มต้น ไม่ใส่ flag ปรับเกณฑ์ · ถ้าจะเปลี่ยนค่าเกณฑ์ต้องบันทึกในตาราง "การตัดสินใจสำคัญ" ก่อนรัน และห้ามเปลี่ยนหลังเห็นผล backtest
  · บันทึกรายชื่อหุ้นที่ตัดหรือแก้พร้อมเหตุผลก่อน trial แรก
- `scripts/check_price_export.py <โฟลเดอร์ส่งออก> [--yahoo] [--anomalies]` ตรวจไฟล์ราคาที่ฝั่งโค้ดส่งออกกับสเปก [[h001-data-export-spec]] (sha256, ทศนิยม, ขอบเขตการปัดรายปี, ปฏิทิน) และเทียบผลตอบแทน ปันผล split ราคาเปิด มูลค่าซื้อขายกับ Yahoo · อ่านอย่างเดียว ไม่นับเป็น trial (เพิ่ม 2026-12-03)
- `scripts/fix_h001_prices.py` ใช้ตารางตัดสิน `scripts/h001_price_fixes.csv` กับไฟล์ราคาที่ได้จากฝั่งโค้ด (`prices_source.csv.gz` เก็บไว้ไม่แก้) แล้วเขียน `prices.csv.gz` ที่สคริปต์ทดสอบอ่าน พร้อม MANIFEST · ไม่นับเป็น trial (เพิ่ม 2026-12-04)
- `scripts/h001_kill_criteria.py [--sample out_of_sample|in_sample] [--use E-xxx ...]` ตรวจ kill criteria ทั้ง 3 ข้อของ [[H-001]] จาก frontmatter ของ experiment (ปรับ p-value แบบ Holm–Bonferroni m = 2 แยกตาม HAC และ bootstrap)
  อ่านอย่างเดียว ไม่ตัดสินสถานะเอง · ปฏิเสธเมื่อ variant ใดมีหลาย experiment จนกว่าจะเลือกด้วย `--use` · เตือนเมื่อ Reviewer ยังไม่ pass หรือ `code_ref` ไม่ตรงกัน · ใช้ฟิลด์ `*_exact` ที่ไม่ปัดเศษ (D-2 ของ [[H-001]]) ถ้าไม่มีจะใช้ค่าที่ปัดและติดป้าย BOUNDARY เมื่อการปัดพลิกผลได้ (เพิ่ม 2026-12-03 · self-test ผ่าน)

### 12. ต้องตัดสินก่อนใช้ v1 ได้
- [x] วันเริ่มใช้ข้อมูล 13F และวิธีจัดการ amendment (2026-12-01: bi-temporal ตามวันยื่นจริง)
- [ ] ตรวจว่าแหล่งข้อมูล 13F ที่ใช้มีวันยื่นจริงของทุกฉบับ รวมฉบับแก้ไข
- [ ] แหล่งราคาปรับ corporate actions (ต้องมีรหัสถาวรหรือตารางแปลง ticker พร้อมช่วงวันที่ ตามข้อ 2) · ตรวจแหล่งฟรีแล้ว 2026-12-03 · หุ้นที่ยังซื้อขาย: uSmart `right=2` (เลือก 2026-12-03) · หุ้นที่ถูกถอด: ยังไม่ได้เลือก
- [ ] ทดสอบ coverage กับหุ้นที่ออกจากดัชนีราว 20 ตัว (ทั้งถูกซื้อกิจการและล้มละลาย) ว่า uSMART และ Tiingo มีราคาถึงวันสุดท้ายหรือไม่ ก่อนเลือกแหล่งราคา
- [x] ตัดสินเรื่อง delisting return ของ [[H-001]]: หาแหล่งที่มี หรือบันทึกเป็น deviation จาก pre-registration ก่อนรัน experiment แรก (2026-12-03: บันทึกเป็น D-1 ใน [[H-001]])
- [ ] เขียนสคริปต์ตรวจความผิดปกติของราคาและ volume (ข้อ 2) และรันก่อน experiment แรก · เขียนแล้ว 2026-12-03 (`scripts/check_price_anomalies.py`, ข้อ 11) ยืนยันค่าเกณฑ์แล้ว 2026-12-03 · ยังไม่ได้รันกับข้อมูลจริง
- [ ] environment ของ vault ไม่มี `pyarrow` จึงอ่าน `prices.parquet` / `membership.parquet` ไม่ได้ (พบ 2026-12-03) · ส่งออกข้อมูลเป็น `.csv.gz` หรือขอเพิ่ม dependency ที่ repo ฐาน
- [ ] universe
- [x] ยืนยันไฟล์ review ของ membership [[H-001]]: `scripts/h001_cik_review.csv` (30 แถว), `scripts/h001_ticker_alias_review.csv` (17 แถว), `scripts/h001_membership_exclusions.csv` (1 แถว) · ผู้ใช้ยืนยันทั้ง 3 ไฟล์ตามที่เสนอ 2026-12-03
- [ ] ฝั่งโค้ดส่งราคาให้ครบทุก asset ใน `membership_assets.csv` (ตอนนี้ 153 จาก 850) รวมราคาใต้ ticker เดิม เช่น Gen Digital ใต้ SYMC (2008–2019) และ NLOK (2019–2022) และติด asset_id ตาม `membership_assets.csv` ไม่ใช่ CIK ปัจจุบัน
- [ ] ตัดสินว่าจะแยก asset ที่เหตุการณ์บริษัท (แยกตัว/ควบรวม) หรือไม่ เช่น FOXA 2008–2025 ครอบสามบริษัท
- [ ] ช่วง in-sample / out-of-sample
- [ ] ขนาด embedding และ K
- [ ] เกณฑ์เปิด / ปิดสถานะ
- [ ] สมมติฐานค่ายืมหุ้น
- [ ] งบ trial ต่อ hypothesis
- [x] วิธีคำนวณช่วงความเชื่อมั่นหรือ significance ของตัววัดหลัก (ข้อ 9) (2026-12-01: HAC delta method + circular block bootstrap ของผลต่าง Sharpe)
- [ ] กำหนดจำนวนรอบ bootstrap และขนาด block ในสคริปต์ (ข้อ 9)
- [ ] ตัดสินว่าจะใช้ baseline คู่จากราคาล้วน (ADF) ในข้อ 8 หรือไม่ และ window ของ regression
- [ ] แหล่ง industry ย้อนหลังพร้อมวันที่ (SIC, GICS หรือ Fama–French) และระดับที่ใช้ สำหรับ baseline industry ในข้อ 8
- [ ] หาแหล่งรายชื่อคู่แข่งของหุ้นสหรัฐที่มีย้อนหลังพร้อมวันที่ (สำหรับ baseline ตัวเลือก "คู่แข่งตามรายงานนักวิเคราะห์" ในข้อ 8) หรือตัดตัวเลือกนี้ทิ้ง

## ความรู้ที่ใช้
- concept: [[statistical-arbitrage]] · [[pair-selection]] · [[cointegration]] · [[mean-reversion]] · [[asset-embeddings]] · [[embeddings]] · [[retrieval-augmented-generation]] · [[look-ahead-bias]] · [[community-detection]]
- source: [[marupanthorn-statistical-arbitrage-2025]] · [[marupanthorn-statarb-notebook-2026]] · [[popquants-statistical-arbitrage-workshop-2026]] · [[popquants-13f-word2vec-strategy3-2026]]
- paper (สำหรับ [[H-004]]): [[edge-2024-graphrag]] · [[han-2026-rag-vs-graphrag]] · [[guo-2025-lightrag]] (graph แบบไม่มี community อัปเดตทีละงวดได้ แต่ไม่มีมิติเวลา) · [[rasmussen-2025-zep-graphiti]] (graph เวลาสองแกน ใช้ออกแบบ point-in-time สำหรับ [[H-005]]) · [[bastakoti-2026-graph-rag-sentiment]] (graph หุ้นจากข่าว ไม่มีการทดสอบกับราคา) · [[barry-2025-graphrag-finance]] (graph/fact บน filing · ตัวอย่าง schema ที่รั่วจากชุดทดสอบ) · [[lee-2026-stock-kg-reasoning]] (graph หุ้นเกาหลีจากข้อมูลโครงสร้าง · เส้นคู่แข่งจากรายงานนักวิเคราะห์ · ไม่มีการวัดผล) · [[li-2025-finkario]] (backtest สัญญาณ graph RAG · ตัวอย่างข้อบกพร่องที่โปรโตคอล v1 กันไว้) · [[kumar-2026-finreflectkg]] (triplet จาก 10-K ผิดบ่อยที่สุดเรื่องเวลา) · [[stepanov-2026-gliner-relex]] (โมเดลเล็กดึงเส้นหุ้น–หุ้น ตัวเลือกของ H-004) · [[zaratiana-2024-gliner]] (ต้นฉบับ GLiNER ไม่มี entity linking) · [[stepanov-2026-gliner-biencoder]] (รุ่นที่ Bastakoti ใช้ · แนว entity linking GLiNKER) · [[araci-2019-finbert]] (sentiment ระดับประโยค ข้อมูลฝึก 2008–2010)
- paper (สำหรับ [[H-005]]): [[traag-2019-leiden]] (Leiden: ต้นฉบับของการแบ่ง community ที่รับประกันว่ากลุ่มเชื่อมกัน) · [[jin-2023-correlation-clustering]] (signed clustering บน correlation ของราคาแล้วเทรดในกลุ่ม · ผลใกล้กับกลุ่มตาม industry FF12 จึงสนับสนุนให้ใช้ industry เป็น baseline ในข้อ 8 · ไม่หักต้นทุน) · [[korniejczuk-2024-graph-clustering]] (replicate Jin แล้วผลหายเมื่อหักต้นทุน 0.05% · ตัวอย่างการใช้ out-of-sample ซ้ำและกำไรกระจุกในหุ้นสองตัว · รายชื่อ S&P 500 ในอดีตจาก GitHub ของ Farrell เป็นตัวเลือก universe)
- paper (ขั้นจับคู่ของโปรโตคอล v1 ข้อ 5 ใช้ได้ทุกวิธี): [[tatsumura-2023-market-graph]] (market graph intraday · เส้นทางอ้อมผ่านหุ้นตัวที่สาม · หลักฐานเรื่องกำไรอ่อน) · [[saric-2024-preference-graph]] (รวมสัญญาณของทุกคู่เป็นคะแนนรายหุ้นด้วย potential method แนวเดียวกับ triangulation · spread 1:1 ถึง t−1 · ไม่มี out-of-sample) · [[qureshi-2024-graphical-matching]] (maximum weight matching ให้หุ้นอยู่ได้คู่เดียว ลด covariance และ turnover เทียบ top-K · ช่วงเดียวไม่มี out-of-sample) · concept [[pair-selection]]
- paper (สำหรับ [[H-003]]): [[luan-2021-sparse-dense]] · [[thakur-2021-beir]] · [[chen-2024-m3-embedding]]
- paper: [[zhu-2026-graph-factor-statarb]] (graph ช่วยสร้าง residual รายวัน · ตัวอย่างการออกแบบ: universe point-in-time ด้วย PERMNO, ablation แบบ identity graph, ทดสอบผลต่าง Sharpe ด้วย HAC และ block bootstrap ซึ่งเป็นตัวเลือกของข้อ 9 · ผลติดลบที่ 5 bps) · [[avellaneda-2010-statistical-arbitrage]] (generalized pairs trading ด้วย β สำหรับ [[H-001]]) · [[rad-2016-pairs-trading]] (เทียบ 1:1 Distance vs OLS β Cointegration 1962–2014 สำหรับ [[H-001]] · หลังต้นทุนสูสีแต่ β เด่นช่วงวิกฤต) · [[ramos-requena-2020-pair-formation]] (สูตรน้ำหนักคง gross exposure 1/(b+1) และ 6 วิธีหา b บนชุดคู่เดียวกันสำหรับ [[H-001]] · มี survivorship bias) · [[shcherbyna-2026-phantom-mean-reversion]] (กัน phantom P&L ของ rolling/Kalman β ด้วย leg accounting + random-walk null test สำหรับ [[H-001]]) · [[clegg-2018-partial-cointegration]] (PCI คง β แยก M_t+R_t ด้วย Kalman บน S&P 500 1990–2015 สำหรับ [[H-001]] · ชนะ GGR/CI รวมช่วง แต่ติดลบหลัง 2010) · [[triantafyllopoulos-2011-dynamic-spreads]] (Bayesian TVAR(1) ติดตาม |B_t| < 1 + สูตร FLS ปรับ β_t แบบ recursive สำหรับ [[H-001]] · ไม่มี backtest) · [[mikolov-2013-word2vec]] · [[mikolov-2013-phrases]] (ที่มาของ Word2Vec และ negative sampling สำหรับ [[H-002]]) · [[gabaix-2025-asset-embeddings]] (asset embeddings จาก holdings สำหรับ [[H-002]])
- บทความ: [[qureshi-2024-graphical-matching-explained]] · [[zhu-2026-graph-factor-statarb-explained]] · [[tatsumura-2023-market-graph-explained]] · [[saric-2024-preference-graph-explained]] · [[korniejczuk-2024-graph-clustering-explained]] · [[jin-2023-correlation-clustering-explained]] · [[avellaneda-2010-statistical-arbitrage-explained]] · [[rad-2016-pairs-trading-explained]] · [[ramos-requena-2020-pair-formation-explained]] · [[shcherbyna-2026-phantom-mean-reversion-explained]] · [[clegg-2018-partial-cointegration-explained]] · [[triantafyllopoulos-2011-dynamic-spreads-explained]] · [[mikolov-2013-word2vec-explained]] · [[mikolov-2013-phrases-explained]] · [[gabaix-2025-asset-embeddings-explained]] · [[marupanthorn-statistical-arbitrage-2025-explained]] · [[popquants-statistical-arbitrage-workshop-2026-explained]]

## การตัดสินใจสำคัญ
| วันที่ | ตัดสินใจอะไร | เพราะอะไร | ที่มา |
|---|---|---|---|
| 2026-11-30 | เปิดโปรเจกต์และเลือกไอเดียสองข้อจากการ ingest เป็น hypothesis ([[H-001]], [[H-002]]) | ผู้ใช้เลือก: hedge ratio เป็นแกนของ pairs trading และการหาคู่ด้วย Word2Vec หรือวิธีคล้ายกัน | บทสนทนากับผู้ใช้ · `log.md` 2026-11-30 |
| 2026-11-30 | ตั้งชื่อโปรเจกต์ `statarb-research` และเชื่อม repo โค้ดผ่าน `code_repo` | ชื่อ `statistical-arbitrage` ชนกับหน้า concept [[statistical-arbitrage]] ส่วนชื่อ repo ไม่จำเป็นต้องตรงกับชื่อไฟล์โปรเจกต์ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | ใช้ PCA แบบ RS-L-Min เป็น baseline หลักของ Word2Vec ใน [[H-002]] แทนการสร้าง hypothesis ใหม่ | RS-L-Min ดีที่สุดบน comovement ใน [[gabaix-2025-asset-embeddings]] (WP p. 30–31) และเป็นการเทียบวิธีเลือกคู่ในคำถามเดียวกัน | บทสนทนากับผู้ใช้ |
| 2026-12-01 | [[H-002]] ใช้ SEC Form 13F ระดับผู้ยื่นเป็นแหล่ง holdings แทนข้อมูลระดับกองทุน (FactSet) | 13F เปิดให้ใช้ฟรี ยอมรับข้อจำกัดว่า [[gabaix-2025-asset-embeddings]] พบว่า 13F ระดับสถาบันแย่กว่าระดับกองทุน (WP p. 22) | บทสนทนากับผู้ใช้ |
| 2026-12-01 | แยกวิธีเลือกคู่เป็น hypothesis ละหนึ่งวิธี ([[H-002]] Word2Vec, [[H-003]] hybrid, [[H-004]] GraphRAG) ภายใต้โปรโตคอลร่วม v1 | hypothesis หนึ่งข้อมีสถานะและ kill criteria เดียว จึงต้องแยกเพื่อให้ตัดสินแต่ละวิธีได้อิสระ · โปรโตคอลร่วมทำให้ผลเทียบกันได้และกัน pre-registration ของแต่ละข้อแตกต่างกันเอง | บทสนทนากับผู้ใช้ |
| 2026-12-01 | เพิ่ม [[H-005]] แยกทางเลือก graph จาก 13F ล้วน (ไม่ใช้ LLM) ออกจาก [[H-004]] | กันปัญหา look-ahead จาก LLM ทั้งหมด และ graph 13F เก็บ snapshot รายไตรมาสได้ ซึ่ง LightRAG ไม่รองรับเวลา ([[guo-2025-lightrag]] p. 10748–10749, 10754) | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: ต้องรายงานช่วงความเชื่อมั่นหรือ significance ทุกการเทียบ | ผลที่ดีกว่าแบบสูสีใกล้จุดเสมอโดยไม่มีการทดสอบอาจเป็นความบังเอิญ ([[guo-2025-lightrag]] p. 10751) · v1 ยังไม่มี experiment จึงแก้ได้โดยไม่ต้องออก v2 | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 2: เก็บ 13F เป็นตาราง bi-temporal ใช้วันยื่นจริงเป็นเวลาที่รู้ และเพิ่มฉบับแก้ไขเป็นแถวใหม่ | point-in-time ต้องกรองด้วยเวลาที่รู้ ไม่ใช่เวลาที่เป็นจริง ([[rasmussen-2025-zep-graphiti]] p. 2–3) · วันยื่นจริงตรงกว่าค่าเลื่อนคงที่ 46 วัน · ปิดสองข้อที่ยังเปิดในข้อ 2 · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | เพิ่ม [[H-006]] กฎปิดสถานะจากการเปลี่ยนแปลงของผู้ถือร่วม | ใช้ประวัติว่าความสัมพันธ์สิ้นสุดเมื่อไร (แนวคิดจาก [[rasmussen-2025-zep-graphiti]] p. 3) เป็นสัญญาณปิดสถานะ ซึ่งโปรโตคอลยังไม่มี | บทสนทนากับผู้ใช้ |
| 2026-12-01 | กำหนดขอบเขต [[H-004]]: graph หุ้น–หุ้นจากข่าวและเอกสารบริษัท สร้างด้วยโมเดลเล็ก (GLiNER, FinBERT) ไม่ใช้ LLM ใหญ่ กรองเอกสารตามวันเผยแพร่ | แยกจาก [[H-005]] (graph 13F) ชัดเจน และลด look-ahead จาก LLM ใหญ่ · แนวทางจาก [[bastakoti-2026-graph-rag-sentiment]] (p. 3) · H-004 ใช้ข้อมูลนอก 13F จึงต้องตีความผลระวังว่าดีขึ้นเพราะข้อมูลหรือเพราะวิธี | บทสนทนากับผู้ใช้ |
| 2026-12-01 | เพิ่ม "คู่แข่งตามรายงานนักวิเคราะห์" เป็น baseline ตัวเลือกในโปรโตคอล v1 ข้อ 8 (ยังไม่ตัดสินว่าจะใช้) | เป็นแหล่งคู่หุ้นที่ไม่ใช้ LLM และไม่มาจาก 13F ใช้แยกว่าวิธี graph ดีกว่าความรู้ของนักวิเคราะห์หรือไม่ ([[lee-2026-stock-kg-reasoning]] pdf p. 2) · ใช้ได้เฉพาะเมื่อมีข้อมูลย้อนหลังพร้อมวันที่ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | [[H-004]] ต้องสุ่มตรวจคุณภาพเส้นหุ้น–หุ้นด้วยคน (งวด, วันเผยแพร่, ความสัมพันธ์มีจริง) บนช่วง in-sample ก่อน pre-register | triplet ที่ดึงอัตโนมัติจาก 10-K ผิดบ่อยที่สุดเรื่องเวลา ([[kumar-2026-finreflectkg]] p. 10) · การตรวจไม่ใช้ผลตอบแทนจึงไม่นับเป็น trial | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: รายงาน concentration (max degree และจำนวนคู่ของคู่ที่ใช้หุ้นร่วม) ทุก experiment เป็นตัววินิจฉัย | หุ้นกระจุกในหลายคู่เพิ่ม covariance โดยที่ Sharpe ไม่บอกที่มา ([[qureshi-2024-graphical-matching]] p. 8, 11–12, 24) · คำนวณจากรายชื่อคู่จึงไม่นับเป็น trial · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 8: เพิ่ม "คู่จากราคาล้วน (ADF t-stat)" เป็น baseline ตัวเลือก (ยังไม่ตัดสินว่าจะใช้) | แยกว่าวิธีที่ใช้ 13F หรือข่าวดีกว่าการเลือกคู่จากราคาที่ใช้กันทั่วไปหรือไม่ ([[qureshi-2024-graphical-matching]] p. 13–14) · ต้องรันใหม่ภายใต้โปรโตคอล เพราะผลของ paper ไม่มี out-of-sample | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 8: industry เป็น baseline บังคับคู่กับ RS-L-Min (คู่ใน industry เดียวกัน หรือกลุ่มตาม industry สำหรับ [[H-008]]) | กลุ่มตาม FF12 ได้ Sharpe ใกล้กับ clustering จากราคาและผลตอบแทนซ้อนกันมาก ([[jin-2023-correlation-clustering]] WP p. 13, 16) · ถ้าไม่เทียบกับ industry อาจสรุปผิดว่าวิธีใหม่มีประโยชน์ · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: รายงาน turnover ผลก่อน/หลังต้นทุน และ break-even bps ทุก experiment | งานที่อ่านแล้วไม่หักต้นทุน ([[jin-2023-correlation-clustering]] WP p. 6, 9) หรือหักแบบไม่ผูกกับ turnover ([[qureshi-2024-graphical-matching]] p. 18) · break-even bps ทำให้เทียบข้ามสมมติฐานต้นทุนได้ · ไม่นับเป็น trial เพิ่ม | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: รายงานกำไรกระจุกรายหุ้น (สัดส่วนจากหุ้น 5 ตัวแรก และผลเมื่อตัดตัวที่ทำกำไรสูงสุด) ทุก experiment | ผลรวมสูงอาจมาจากหุ้นไม่กี่ตัว ([[korniejczuk-2024-graph-clustering]] p. 20, 26) · คำนวณจากผลรันเดิมจึงไม่นับเป็น trial · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 2: ผูกหุ้นด้วยรหัสถาวรแทน ticker และตรวจความผิดปกติของราคา/volume ก่อน experiment แรก | ticker เปลี่ยนเจ้าของได้ และกำไรหลักของ [[korniejczuk-2024-graph-clustering]] มาจาก ticker ที่ข้อมูลน่าสงสัย (p. 20) · การตรวจใช้ราคาและ volume ไม่ใช้ผลกลยุทธ์ จึงไม่นับเป็น trial | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: รายงานผลเมื่อเทรดที่ราคาเปิดวัน t+1 คู่กับผลหลักทุก experiment | งานที่สมจริงกว่าใช้ราคาเปิดวันถัดไป ([[saric-2024-preference-graph]] WP p. 8) และการเลื่อนหนึ่งวันลด alpha ได้มาก ([[popquants-statistical-arbitrage-workshop-2026]] p. 36) · config เดิมจึงไม่นับเป็น trial เพิ่ม · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 9: ทดสอบผลต่าง Sharpe ด้วย HAC delta method และ circular block bootstrap | เป็นวิธีที่ [[zhu-2026-graph-factor-statarb]] ใช้แยกผลของ graph (WP p. 15) · ปิดรายการที่ยังเปิดในข้อ 12 · ใช้วิธีเดียวทุก hypothesis | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 8: บังคับ ablation แบบไม่มี graph สำหรับ [[H-004]], [[H-005]], [[H-008]] | แยกผลของ graph ออกจากผลของส่วนอื่นของวิธี ([[zhu-2026-graph-factor-statarb]] WP p. 13) · v1 ยังไม่มี experiment จึงแก้ได้ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | โปรโตคอล v1 ข้อ 2: ข้อมูลรายงวดทุกชนิดใช้ตามวันเผยแพร่แบบ bi-temporal | ขยายกติกาของ 13F ให้ครอบคลุมข้อมูลที่อาจเพิ่มภายหลัง · กันปัญหาแบบ macro "ณ วันเดียวกัน" ใน [[zhu-2026-graph-factor-statarb]] (WP p. 10–12) | บทสนทนากับผู้ใช้ |
| 2026-12-02 | Pre-register [[H-001]] แยกจาก 13F โดยใช้คู่ SSD ต่ำสุด 20 คู่ใน GICS sector เดียวกันบน S&P 500 point-in-time เทียบ `static_ret_ols` และ `rolling_ret_ols_60d` กับ `ew_1to1` (IS 2010–2018, OOS 2019–2025, ต้นทุน 5 bps + short borrow 50 bps/ปี) | แยกคำถาม hedge ratio ออกจาก 13F เด็ดขาด · คง gross exposure ตาม [[ramos-requena-2020-pair-formation]] (p. 5) · บังคับ leg P&L + random-walk null test ตาม [[shcherbyna-2026-phantom-mean-reversion]] (WP p. 2, 6) · ใช้ return OLS เลี่ยง spurious regression หลังเห็น OLS ระดับราคาไม่ชนะ 1:1 ใน [[rad-2016-pairs-trading]] และ [[clegg-2018-partial-cointegration]] | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] deviation D-1: รันโดยไม่มี delisting return (สคริปต์นับเป็น 0 ที่ราคาปิดวันสุดท้ายที่มีข้อมูล) และติดป้าย `broker-delisted-coverage-unverified` ทุก experiment · ไม่แก้ Pre-registration หรือ kill criteria | ตรวจแหล่งฟรีแล้วไม่มีแหล่งไหนให้ `delist_ret` (ข้อ 2 "ผลตรวจแหล่งข้อมูลฟรี") · บันทึกตอน trial ทั้ง vault = 0 · bias น่าจะทำให้ผลดีเกินจริงและกระทบ kill criteria ข้อ 3 มากที่สุด (interpretation เรา) | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] deviation D-2: test script เก็บ Sharpe, ผลต่าง Sharpe และ p-value แบบไม่ปัดเศษในฟิลด์ `*_exact` (commit `d29fa61`) และ `h001_kill_criteria.py` ใช้ค่าเหล่านี้ตัดสิน | การปัด p 4 ตำแหน่ง / Sharpe 3 ตำแหน่งพลิกผล kill criteria ได้เมื่อค่าชิดเกณฑ์ · ไม่เปลี่ยนการคำนวณ (dry-run บนข้อมูลจำลองก่อนและหลังแก้ได้เลขเท่ากัน) · บันทึกตอน trial ทั้ง vault = 0 | บทสนทนากับผู้ใช้ |
| 2026-12-03 | ยืนยันค่าเกณฑ์ของ `scripts/check_price_anomalies.py` ตามค่าเริ่มต้น (commit `f9bec81`): ผลตอบแทนรายวัน ≥ 50% · spike ≥ 25% แล้วกลับ ≥ 20% · ช่องว่าง ≥ 5 วันทำการ · ราคาซ้ำ ≥ 5 วัน · volume ศูนย์ ≥ 5 วัน · dollar volume < 1% ของ median สมาชิกเดือนเดียวกัน ≥ 3 เดือน | ล็อกเกณฑ์ก่อนเห็นข้อมูลจริงและผล backtest ตามโปรโตคอล v1 ข้อ 2 · การตรวจใช้ราคาและ volume เท่านั้นจึงไม่นับเป็น trial · เกณฑ์เป็นตัวคัดรายการให้คนตัดสิน ไม่ตัดหุ้นอัตโนมัติ | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] deviation D-3: ข้อมูลราคาเริ่ม 2008-08 แทน 2009-01 (membership เริ่มไม่ช้ากว่า 2009-07) | test script เริ่ม cohort แรกของ in-sample ที่ 2009-08 ซึ่งต้องใช้ formation ตั้งแต่ 2008-08 · ถ้าเริ่ม 2009-01 cohort ช่วงแรกได้ formation 7–11 เดือน ขัดกับ signal ที่ pre-register · ไม่แก้สคริปต์ · บันทึกตอน trial ทั้ง vault = 0 · ดู [[h001-data-export-spec]] | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] D-4: ราคาปรับแบบ total return (split + ปันผลเงินสด) ทั้ง `adj_close` และ `adj_open` · `volume` ปรับเฉพาะ split | pre-registration เขียนแค่ "ปรับ corporate actions" · ขา short ต้องจ่ายปันผลตาม P&L จริง ราคาที่ไม่รวมปันผลทำให้คู่ที่ short หุ้นปันผลสูงดูดีเกินจริง · บันทึกตอน trial = 0 | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] D-5: GICS sector ณ วันสิ้นเดือนนั้น (Wikipedia revision ล่าสุดไม่เกินสิ้นเดือน) ห้ามค่าว่าง เติมจากเดือนก่อนหน้าหรือเดือนหลังพร้อมนับจำนวน | สอดคล้องกับ universe point-in-time และกัน look-ahead จาก sector ปัจจุบัน · สคริปต์แปลงค่าว่างเป็น sector `"nan"` · กติกาเติมค่าเป็นของเราเสนอ ผู้ใช้ตัดสินเรื่อง sector ณ เวลานั้น · บันทึกตอน trial = 0 | บทสนทนากับผู้ใช้ |
| 2026-12-03 | [[H-001]] แหล่งราคาหุ้นที่ยังซื้อขาย: uSmart `right=2` (ปรับย้อนหลังจากวันเข้าตลาด รวม split + ปันผล) · volume = volume ดิบ × close ดิบ ÷ adj_close · asset_id = `CIK` 10 หลัก (+ `-ticker` สำหรับหุ้นต่าง class) ใช้ใน prices และ membership · ไม่ตั้ง deviation ใหม่ เพิ่มหมายเหตุใน D-4 | ฝั่งโค้ดพบว่า `right=1` ปัด 3 ตำแหน่งแล้วราคาอดีตคลาดหลายสิบ bps (ข้อกล่าวอ้าง ยังไม่ได้ตรวจซ้ำ) · vault ตรวจไฟล์ `right=2` นำร่อง 3 หุ้นกับ Yahoo แล้ว: total return จริง, ปัดคลาด < 0.08 bps, ราคาเปิดใช้ตัวคูณเดียวกัน, มูลค่าซื้อขายตรง ([[h001-data-export-spec]]) · หุ้นที่ถูกถอดยังไม่มีแหล่ง | คำขอจากฝั่งโค้ดผ่านผู้ใช้ · ประเมินโดย claude-opus-5-5 |
| 2026-12-03 | [[H-001]] membership: vault สร้าง `membership.csv.gz` เอง จากรายชื่อ Farrell + sector ของ Wikipedia ณ สิ้นเดือน และยืนยันตัวตนบริษัทด้วย SEC EDGAR (ทางเลือกที่ 1) · CIK จาก Wikipedia + ชื่อเทียบ SEC + ตาราง review 3 ไฟล์ใน `scripts/` · ไม่จับคู่ด้วยช่วงเดือนที่ทับกัน | ผู้ใช้เลือกให้ vault สร้างและเลือกทางที่ 1 · Farrell ใช้ ticker ปัจจุบันแทน ticker ในอดีต 3.0% ของ member-month จึงต้องยืนยันด้วย CIK · ช่วงเดือนอย่างเดียวจับ APH เข้ากับ ASH ผิด · ไฟล์ review รอผู้ใช้ยืนยัน ([[h001-data-export-spec]]) | บทสนทนากับผู้ใช้ |
| 2026-12-04 | [[H-001]] ข้อมูลราคาที่ผิด 4 ตัว (ผู้ใช้มอบให้ vault ตัดสิน): **แก้** T (ตัวคูณวันแยก WarnerMedia 2022-04-11) และ PANW (แถว 2024-12-13 ราคาครึ่งเดียวก่อน split) ด้วยการคูณค่าคงที่ให้ผลตอบแทนวันนั้นเท่ากับ Yahoo · **ตัด** แถว GEN ก่อน 2022-11-08 และ COHR ก่อน 2022-09-08 ที่เป็นราคาของบริษัทอื่นซึ่งเคยใช้ ticker นั้น | T และ PANW ผิดวันเดียว วันอื่นตรงกับ Yahoo · GEN และ COHR ก่อนช่องว่างต่างจาก Yahoo เกือบทุกวัน และ SEC ยืนยันว่า CIK เป็นของ Gen Digital (เดิม Symantec) และ Coherent Corp (เดิม II-VI) · ตารางตัดสิน `scripts/h001_price_fixes.csv` · ไฟล์ที่ได้รับเก็บไว้เป็น `prices_source.csv.gz` | ผู้ใช้มอบหมาย · ตัดสินโดย claude-opus-5-5 |

## คำถามที่ยังเปิด
- สคริปต์ทดสอบของ hypothesis ต้องอยู่ใน `scripts/test_*.py` ของ vault
- แหล่งข้อมูลราคาปรับ corporate actions ที่จะใช้ · holdings ใช้ 13F ระดับผู้ยื่น (ตัดสินใจ 2026-12-01) เก็บแบบ bi-temporal ตามวันยื่นจริง (ตัดสินใจ 2026-12-01) · ยังต้องตรวจว่าแหล่งข้อมูลมีวันยื่นของฉบับแก้ไข
- จำนวน trial นับรวมทั้ง vault: การกรองคู่จำนวนมากต้องนับเป็น trial อย่างไร (ดู [[cointegration]] คำถามที่ยังเปิด)
