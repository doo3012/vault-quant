---
type: project
title: "Statistical Arbitrage"
status: active
summary: "วิจัย pairs trading / StatArb ในหุ้น: วิธีสร้าง spread (hedge ratio vs 1:1) และวิธีเลือกคู่ (embedding จากการถือหุ้นร่วม vs baseline) โดยวัดผลสุทธิหลังต้นทุนแบบ out-of-sample"
code_repo: "https://github.com/doo3012/statistical-arbitrage"
started: 2026-11-30
model: "claude-opus-5-5"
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

## งานของโปรเจกต์นี้
**idea**
- [[H-001]] spread ที่ใช้ hedge ratio ดีกว่า spread 1:1 หรือไม่
- [[H-002]] เลือกคู่ด้วย embedding ของการถือหุ้นร่วม (Word2Vec หรือวิธีคล้ายกัน) ดีกว่า baseline หรือไม่

**preregistered / testing / promoted / rejected**
- (ยังไม่มี)

## ความรู้ที่ใช้
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]] · [[asset-embeddings]] · [[look-ahead-bias]]
- source: [[marupanthorn-statistical-arbitrage-2025]] · [[popquants-statistical-arbitrage-workshop-2026]] · [[popquants-13f-word2vec-strategy3-2026]]
- paper: [[avellaneda-2010-statistical-arbitrage]] (generalized pairs trading ด้วย β สำหรับ [[H-001]]) · [[mikolov-2013-word2vec]] · [[mikolov-2013-phrases]] (ที่มาของ Word2Vec และ negative sampling สำหรับ [[H-002]]) · [[gabaix-2025-asset-embeddings]] (asset embeddings จาก holdings สำหรับ [[H-002]])
- บทความ: [[avellaneda-2010-statistical-arbitrage-explained]] · [[mikolov-2013-word2vec-explained]] · [[mikolov-2013-phrases-explained]] · [[gabaix-2025-asset-embeddings-explained]] · [[marupanthorn-statistical-arbitrage-2025-explained]] · [[popquants-statistical-arbitrage-workshop-2026-explained]]

## การตัดสินใจสำคัญ
| วันที่ | ตัดสินใจอะไร | เพราะอะไร | ที่มา |
|---|---|---|---|
| 2026-11-30 | เปิดโปรเจกต์และเลือกไอเดียสองข้อจากการ ingest เป็น hypothesis ([[H-001]], [[H-002]]) | ผู้ใช้เลือก: hedge ratio เป็นแกนของ pairs trading และการหาคู่ด้วย Word2Vec หรือวิธีคล้ายกัน | บทสนทนากับผู้ใช้ · `log.md` 2026-11-30 |
| 2026-11-30 | ตั้งชื่อโปรเจกต์ `statarb-research` และเชื่อม repo โค้ดผ่าน `code_repo` | ชื่อ `statistical-arbitrage` ชนกับหน้า concept [[statistical-arbitrage]] ส่วนชื่อ repo ไม่จำเป็นต้องตรงกับชื่อไฟล์โปรเจกต์ | บทสนทนากับผู้ใช้ |
| 2026-12-01 | ใช้ PCA แบบ RS-L-Min เป็น baseline หลักของ Word2Vec ใน [[H-002]] แทนการสร้าง hypothesis ใหม่ | RS-L-Min ดีที่สุดบน comovement ใน [[gabaix-2025-asset-embeddings]] (WP p. 30–31) และเป็นการเทียบวิธีเลือกคู่ในคำถามเดียวกัน | บทสนทนากับผู้ใช้ |
| 2026-12-01 | [[H-002]] ใช้ SEC Form 13F ระดับผู้ยื่นเป็นแหล่ง holdings แทนข้อมูลระดับกองทุน (FactSet) | 13F เปิดให้ใช้ฟรี ยอมรับข้อจำกัดว่า [[gabaix-2025-asset-embeddings]] พบว่า 13F ระดับสถาบันแย่กว่าระดับกองทุน (WP p. 22) | บทสนทนากับผู้ใช้ |

## คำถามที่ยังเปิด
- สคริปต์ทดสอบของ hypothesis ต้องอยู่ใน `scripts/test_*.py` ของ vault
- แหล่งข้อมูลราคาปรับ corporate actions ที่จะใช้ · holdings ใช้ 13F ระดับผู้ยื่น (ตัดสินใจ 2026-12-01) แต่ยังต้องกำหนดวิธีจัดการ amendment แบบ point-in-time
- จำนวน trial นับรวมทั้ง vault: การกรองคู่จำนวนมากต้องนับเป็น trial อย่างไร (ดู [[cointegration]] คำถามที่ยังเปิด)
