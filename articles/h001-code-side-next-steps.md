---
type: article
title: "งานที่ฝั่งโค้ดต้องทำต่อสำหรับ H-001 (ณ 2026-12-04)"
about: ["[[H-001]]", "[[h001-data-export-spec]]", "[[statarb-research]]"]
basis: vault
read_min: 4
status: draft
summary: "รายการงานเตรียมข้อมูลราคาที่ฝั่งโค้ดต้องทำก่อนรัน trial แรกของ H-001 หลังตรวจราคาชุดแรก (165 หุ้น): ติด asset_id ตาม membership_assets.csv, ส่งราคาให้ครบ 850 asset (ขาด 697), ดึงราคาใต้ ticker ในอดีต, หาแหล่งราคาหุ้นที่ถูกถอด, สร้างชุดเต็มจากโค้ดที่ commit แล้ว"
project: statarb-research
model: "claude-fable-5-2"
as_of: 2026-12-04
tags: [article, data-spec]
created: 2026-12-04
---

# งานที่ฝั่งโค้ดต้องทำต่อสำหรับ H-001 (ณ 2026-12-04)

โน้ตนี้สรุปงานที่ pipeline ใน repo โค้ด (`code_repo` ของ [[statarb-research]]) ต้องทำต่อ หลัง vault ตรวจราคาชุดแรกเมื่อ 2026-12-04
รายละเอียดของรูปแบบไฟล์และเหตุผลอยู่ใน [[h001-data-export-spec]] โน้ตนี้ไม่ได้เพิ่มกติกาใหม่ และเป็นภาพ ณ วันที่เขียน

## สรุปสั้นก่อนอ่าน
- ยังรัน trial แรกของ [[H-001]] ไม่ได้ เพราะไฟล์ราคามีแค่ 153 จาก 850 asset ใน membership (fact · [[h001-data-export-spec]] หัวข้อ "ผลตรวจราคาชุดแรก")
- ฝั่งโค้ดเหลืองานเตรียมข้อมูลราคาอย่างเดียว · `membership.csv.gz` vault สร้างเองแล้ว และ backtest ที่ใช้ตัดสินคือสคริปต์ใน vault (fact · [[h001-data-export-spec]] บทนำและหัวข้อ "การสร้าง membership ใน vault")
- ถ้ารันด้วยข้อมูลชุดนี้ universe จะมีแต่หุ้นที่ยังซื้อขายอยู่ ซึ่งเป็น survivorship bias ที่ D-1 ไม่ได้ครอบ (interpretation (เรา) · [[h001-data-export-spec]] หัวข้อ "ผลตรวจราคาชุดแรก")

## งานที่ต้องทำ เรียงตามลำดับ

### 1. ติด `asset_id` ตาม `membership_assets.csv`
- ใช้ ticker + ช่วงเดือนของแต่ละ spell → asset_id แทน CIK ปัจจุบันใน `asset_map.csv` (fact · [[h001-data-export-spec]] หัวข้อ "การสร้าง membership ใน vault")
- ในชุดที่ส่งมา มี 4 ตัวที่เป็นสมาชิกแต่รหัสไม่ตรง: CMCSA (membership ใช้ suffix `-CMCSA` เพราะมี CMCSK ร่วม CIK เดียวกัน), DIS, FOXA, FOX (fact · หัวข้อ "ผลตรวจราคาชุดแรก")
- ทั้งชุดเต็มมี 7 ตัวที่ CIK ของ membership ต่างจาก `asset_map.csv`: CI, APA, FOXA, DIS, XOM, IR, BLK (fact · หัวข้อ "การสร้าง membership ใน vault")
- หุ้นที่รหัสไม่ตรงจะไม่มีราคาและหลุดจากการเลือกคู่โดยไม่มีอะไรเตือน (fact · หัวข้อ "ไฟล์ที่ 2")

### 2. ส่งราคาให้ครบทุก asset ใน membership
- asset ที่ไม่มีแถวราคาเลยมี 697 ตัว · ตัวตรวจความผิดปกตินับ `member-no-price` 698 ตัว เพราะรวม Gen Digital (`CIK0000849399`) ที่มีราคาเฉพาะตั้งแต่ 2022-11-08 แต่เป็นสมาชิกตั้งแต่ 2008-08 (fact · คำสั่งท้ายโน้ต และ `data/usmart_sp500/anomaly_report.csv`)
- spell ที่ขาดราคาและยังเป็นสมาชิกถึง 2025-12 มี 351 spell · spell ที่ขาดและจบก่อนนั้นมี 380 spell (fact · คำสั่งท้ายโน้ต)
- กลุ่มแรกน่าจะดึงจาก uSmart `right=2` ได้ กลุ่มหลังต้องดูทีละตัวว่ายังซื้อขายอยู่หรือถูกถอดแล้ว (interpretation (เรา) · ยังไม่ได้ตรวจ)

### 3. ดึงราคาใต้ ticker ในอดีตของแต่ละ spell
- Gen Digital ต้องดึงใต้ SYMC (2008-08..2019-10) และ NLOK (2019-11..2022-10) ตาม `membership_assets.csv` (fact · หัวข้อ "ผลตรวจราคาชุดแรก")
- ห้ามดึงด้วย ticker อย่างเดียว เพราะ ticker ถูกบริษัทอื่นใช้ซ้ำได้ (fact · หัวข้อ "รหัสถาวร `asset_id`") · ชุดแรกมีแถวผิดบริษัทใน GEN และ COHR ที่ vault ตัดออกแล้ว (fact · หัวข้อ "ผลตรวจราคาชุดแรก")

### 4. หาแหล่งราคาของหุ้นที่ถูกถอดจากตลาด
- uSmart มีเฉพาะหุ้นที่ยังซื้อขาย ตัวเลือกที่จดไว้คือ Tiingo ยังไม่ได้เลือก (fact · หัวข้อ "แหล่งราคา")
- ก่อนเลือก ให้ทดสอบ coverage กับหุ้นที่ออกจากดัชนีราว 20 ตัว ทั้งถูกซื้อกิจการและล้มละลาย ว่ามีราคาถึงวันสุดท้ายหรือไม่ (fact · [[statarb-research]] โปรโตคอล v1 ข้อ 12)
- แหล่งใหม่ต้องเป็น total return ตาม D-4 · เทียบกับ uSmart ด้วยผลตอบแทนรายวัน ไม่เทียบระดับราคา · หุ้นหนึ่งตัวใช้แหล่งเดียวตลอดช่วง (fact · หัวข้อ "ไฟล์ที่ 1")

### 5. สร้างชุดเต็มจากโค้ดที่ commit แล้ว
- ชุดนำร่อง (pipeline commit `5e64195`) และชุดแรก (`08a1f96`) สร้างจากโค้ดที่มีการแก้ยังไม่ commit (fact · หัวข้อ "ผลตรวจไฟล์ส่งออกนำร่อง" และ "ผลตรวจราคาชุดแรก")

## กติกาของไฟล์ที่ต้องคงไว้
ทุกข้อเป็น fact จาก [[h001-data-export-spec]] หัวข้อ "รูปแบบไฟล์", "ไฟล์ที่ 1", "ช่วงเวลา" และ "ข้อมูลประกอบที่ควรเก็บไว้ข้างไฟล์"
- **รูปแบบ:** `prices.csv.gz` เท่านั้น ไม่ส่ง `.parquet` · คอลัมน์ `date, asset_id, adj_close, adj_open, volume, ticker`
- **ช่วงเวลา:** 2008-08-01 ถึง 2025-12-31 · แต่ละหุ้นครอบตั้งแต่ 12 เดือนก่อนเดือนแรกที่เป็นสมาชิก ถึง 6 เดือนหลังเดือนสุดท้าย หรือถึงวัน delist ถ้าเร็วกว่า
- **ปฏิทิน:** วันเทรดของตลาดสหรัฐชุดเดียวกันทุกหุ้น ไม่มีแถวในวันตลาดปิด และไม่ forward-fill
- **หุ้นที่ delist:** แถวสุดท้ายคือวันซื้อขายจริงวันสุดท้าย
- **คอลัมน์ที่ห้ามส่ง:** `delist_ret` และ `includes_delisted` (D-1 ใน [[H-001]])
- **volume:** volume ดิบ × close ดิบ ÷ adj_close
- **MANIFEST:** แหล่งของแต่ละส่วน วันที่ดึง วิธีปรับราคา commit ของ pipeline และ sha256

## เรื่องที่ฝั่งโค้ดควรรู้
- **T และ PANW:** vault แก้ด้วยตัวคูณคงที่ใน `scripts/h001_price_fixes.csv` กับไฟล์ที่ได้รับ (fact · หัวข้อ "ผลตรวจราคาชุดแรก")
  ถ้าฝั่งโค้ดแก้สองตัวนี้ที่ต้นทางในชุดใหม่ ต้องแจ้ง vault เพื่อถอดกฎออกจากตาราง ไม่อย่างนั้นตัวคูณจะถูกใช้ซ้ำกับข้อมูลที่ถูกแล้ว (interpretation (เรา) · จากวิธีทำงานของ `scripts/fix_h001_prices.py` ยังไม่ได้ทดสอบกับชุดใหม่)
- **หุ้นนอก membership:** ชุดแรกมี 12 asset_id ที่ไม่อยู่ใน membership (fact · คำสั่งท้ายโน้ต) · สี่ตัวคือรหัสไม่ตรงในข้อ 1 (CMCSA, DIS, FOXA, FOX)
  อีกแปดตัวคือ CASY, COHR, FLEX, TWLO, LITE, OKTA, RDDT, MRVL ซึ่งไม่ต้องส่งก็ได้ (interpretation (เรา) · สคริปต์เลือกหุ้นจาก membership)
- **open question:** `right=2` เปลี่ยนราคาในอดีตเมื่อมีปันผลหรือ split ใหม่หรือไม่ ควรส่งออกซ้ำภายหลังแล้วเทียบช่วงที่ทับกัน ([[h001-data-export-spec]] หัวข้อ "แหล่งราคา")
- **open question:** จะแยก asset ที่เหตุการณ์บริษัท (เช่น FOXA 2008–2025 ครอบสามบริษัท) หรือไม่ ยังไม่ตัดสิน ถ้าตัดสินให้แยก `membership_assets.csv` จะเปลี่ยน ([[statarb-research]] โปรโตคอล v1 ข้อ 12)

## หลังได้ไฟล์ชุดเต็ม vault ทำอะไรต่อ
ตาม [[h001-data-export-spec]] หัวข้อ "ขั้นตรวจหลังส่งออก" ทุกขั้นก่อนข้อสุดท้ายไม่นับเป็น trial
1. `uv run python scripts/check_price_export.py <โฟลเดอร์ส่งออก> --yahoo`
2. `uv run python scripts/check_price_anomalies.py` ด้วยเกณฑ์ที่ล็อกไว้ แล้วตัดสินรายชื่อที่จะตัดหรือแก้
3. `uv run python scripts/test_h001_hedge_ratio.py --hypothesis H-001 --variant ew_1to1 --sample in_sample --dry-run` ต้องไม่มีบรรทัด `REFUSED`
4. รัน in-sample จริงด้วย `/log-experiment`

## เครดิตและแหล่งที่มา
- เนื้อหามาจาก [[h001-data-export-spec]], [[statarb-research]] และ [[H-001]] ณ commit `e3aa31a`
- ตัวเลข 697, 351, 380 และรายชื่อ 12 asset นอก membership มาจากคำสั่งนี้ รัน 2026-12-04 กับ `data/usmart_sp500/` (gitignored · `prices.csv.gz` sha256 `d98cc355…`)

```bash
uv run python - <<'EOF'
import pandas as pd
d = 'data/usmart_sp500/'
ma = pd.read_csv(d + 'membership_assets.csv', dtype=str)
p = pd.read_csv(d + 'prices.csv.gz', dtype={'asset_id': str}, usecols=['asset_id', 'ticker'])
have, mem = set(p.asset_id), set(ma.asset_id)
print(len(mem - have), sorted(p[p.asset_id.isin(have - mem)].groupby('asset_id').ticker.last()))
miss = ma[~ma.asset_id.isin(have)]
print((miss.last_month >= '2025-12').sum(), (miss.last_month < '2025-12').sum())
EOF
```

> เนื้อหาเพื่อการศึกษา ไม่ใช่คำแนะนำการลงทุน
