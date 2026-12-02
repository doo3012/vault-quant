---
type: source
id: marupanthorn-statarb-notebook-2026
title: "Statistical Arbitrage ในภาษาไทย: Pair Trading · Kalman Filter · Johansen Cointegration · VECM (Jupyter Notebook)"
doc_type: other
authors: ["Pasin Marupanthorn"]
published:
url: ""
sha256: "07699e2ab885fb93b654f3145367c6d931f3d13c76540a9922ebb839e544bf2b"
text_origin: text-layer
ocr_by: ""
locator: section
status: ingested
summary: "Jupyter Notebook 54 cells ประกอบบทบรรยาย StatArb (ข้อมูล Refinitiv 2018–2026): แยกความหมาย price beta (หน่วยหุ้น) vs return beta (สัดส่วนเงินไร้หน่วย), โค้ด Kalman dynamic hedge บนราคาปรับฐาน และ Johansen/VECM บนระดับราคา · ไม่มีโค้ดคำนวณ P&L/backtest และพบ bug แปลงหน่วยซ้ำใน Cell 51"
model: "Gemini 4 Carbon"
tags: [source, statistical-arbitrage, kalman-filter, cointegration, jupyter-notebook]
created: 2026-12-02
---

# Statistical Arbitrage ในภาษาไทย (Jupyter Notebook)

> ไฟล์ Jupyter Notebook (`raw/sources/marupanthorn-2025-code/Statistical_Arbitrage_Thai.ipynb` · 54 cells · sha256 `07699e2ab885…`) ที่ผู้ใช้ระบุว่าเป็นซอร์สโค้ดประกอบ [[marupanthorn-statistical-arbitrage-2025]]
> · แปลงเป็นข้อความพร้อมตัวบอกตำแหน่งที่ `raw/sources/marupanthorn-statarb-notebook-2026.source.txt` · อ้างตำแหน่งเป็น `Cell 0..53`
> · **ไม่มีวันที่เผยแพร่พิมพ์ในตัว notebook** (จึงเว้น `published` ไว้ · ข้อมูลในไฟล์ถึงวันที่ `2026-11-19` และชื่อผู้เขียนอ้างตามที่มาที่ผู้ใช้แจ้ง ไม่ได้พิมพ์ชื่อผู้เขียนใน cell)
> · ไม่มีไฟล์ CSV ย่อย (`refinitiv_metals_daily_2018_2026.csv`, `refinitiv_thai_market_daily_2018_2026.csv`) แนบมาในโฟลเดอร์ `raw/` แต่ตัวเลขตารางทั้งหมดถูกบันทึกค้างไว้ใน cell output ของ `.ipynb` แล้ว

## สรุป 3 บรรทัด
- สาธิตโค้ดจริงบนข้อมูลรายวัน Refinitiv ช่วงปี 2018–2026 (แบ่ง Train `2018-01-01..2023-12-31` และ Test `2024-01-01..2026-11-19`) บนโลหะมีค่า (`Gold`, `Silver`, `Platinum`) และตลาดไทย (`SET50` กับหุ้นใหญ่ 5 ตัว) (Cells 0, 2–4, 13)
- แยกความหมายทางมิติชัดเจนระหว่าง `price beta` (อัตราส่วนจำนวนหน่วยสำหรับทดสอบ cointegration บนระดับราคา) กับ `return beta` (สัดส่วนเงินไร้หน่วยจาก log return ต้องคูณอัตราส่วนราคาจึงเป็นจำนวนหน่วย) พร้อมโค้ด Kalman dynamic hedge บนราคาหารวันแรก และ Johansen/VECM บนราคาดิบ (Cells 16, 19–20, 36, 45–49)
- **ไม่มีการคำนวณ P&L หรือรัน backtest วัด Sharpe** (หยุดที่สถานะ `position ∈ {−1, 0, +1}` ใน Cell 41) และพบข้อผิดพลาดสำคัญใน **Cell 51** ที่นำ eigenvector บนราคาดิบไปคิดเป็นสัดส่วนดอลลาร์แล้วหารราคาซ้ำอีกรอบจนสัดส่วนหน่วยเพี้ยนจาก `1 : −109.16` เป็น `2.38 : −21,504.76` (Cells 41, 47, 51)

## Claim table
| # | Claim | ประเภท | ที่มา (หน้า / หัวข้อ / นาที) |
|---|---|---|---|
| 1 | ข้อมูลมาจาก Refinitiv / LSEG Workspace API รายวัน: โลหะมีค่า (`Gold`, `Silver`, `Platinum` ใช้ `MID_PRICE` ช่วง `2018-01-01..2026-11-18`, 2,306 แถว) และตลาดไทย (`SET50`, `ADVANC`, `PTT`, `AOT`, `CPALL`, `DELTA` ใช้ `TRDPRC_1` ช่วง `2018-01-03..2026-11-19`, 2,157 แถว) · แบ่ง Train ถึง `2023-12-31` และ Test ตั้งแต่ `2024-01-01` | fact | Cell 0, Cell 2–4, Cell 13 |
| 2 | ตัวอย่าง `Gold–Silver` ในช่วง Train (2018–2023): return correlation สูง `0.7739` (close correlation `0.8723`) แต่ OLS ระดับราคา (`Gold = 556.0013 + 54.0734 × Silver`, `R^2 = 0.7609`) ให้ residual ADF `p = 0.2254` ไม่ผ่านเกณฑ์ 5% — เป็นตัวอย่างจริงว่า correlation สูงไม่เท่ากับ cointegration | fact | Cell 10, Cell 16–17 |
| 3 | แยกความหมาย `price beta` กับ `return beta`: OLS บน log return ของ `Gold–Silver` ช่วง Train ได้ `return beta = 0.3833` (`R^2 = 0.5989`) ซึ่งไม่มีหน่วย ต้องคูณอัตราส่วนราคาสิ้นช่วง Train (`2,062.7950 / 23.7800`) จึงได้จำนวนหน่วยที่ hedge เท่ากับ `33.2498` หน่วย (ต่างจาก `price beta = 54.0734`) | fact | Cell 19–21 |
| 4 | สูตรคำนวณ half-life ในโค้ดจริงถดถอย `Δε_t` บน `[1, ε_{t−1}]` ด้วย OLS ได้ `λ = −0.005293` แล้วใช้ `half_life = −ln(2) / λ = 130.95` วันทำการ พร้อมคำเตือนว่าเมื่อ ADF ไม่ผ่าน ไม่ควรตีความ half-life เป็นหลักฐาน mean reversion โดยลำพัง | fact | Cell 25 |
| 5 | คัดกรองหุ้นไทย 5 ตัวเทียบ `SET50` ในช่วง Train: มีเพียง `CPALL` ที่ผ่าน ADF ที่ 5% (`price beta = 9.0798`, `return beta = 0.4760`, `ADF t = −2.9976`, `p = 0.0351`) ขณะที่หุ้นที่ return correlation สูงกว่าอย่าง `PTT` (`0.7335`, `ADF p = 0.2039`) และ `AOT` (`0.7319`, `ADF p = 0.3038`) ไม่ผ่าน | fact | Cell 29–31 |
| 6 | โค้ด `kalman_dynamic_hedge` ปรับสเกลราคาด้วยค่าวันแรก (`y / y_0`, `x / x_0`) ตั้งต้น `(α, β)` จาก OLS 60 จุดแรก แล้วรัน state-space random walk (`q_beta = 10^−4.6`, `Q = diag(0.04·q_beta, q_beta)`, `r = 10^−3.1`, `P_0 = 0.05·I_2`) แปลง `β` กลับด้วย `y_0 / x_0` และใช้ one-step standardized innovation `residual / √S` เปิดสถานะเมื่อ `|z| ≥ 2` ปิดเมื่อ `|z| < 0.5` | fact | Cell 35–36, Cell 40–41 |
| 7 | ผู้เขียนระบุ failure modes ของ Kalman filter ว่าถ้า `Q` ต่ำไป `β` จะ lag จนเกิดสัญญาณหลอก ถ้า `Q` สูงไป `β` จะไล่ตาม noise จน turnover สูง ต้องจูน `Q/R` ใน Train หรือ walk-forward เท่านั้น และ Kalman แก้ parameter drift แต่ไม่ได้พิสูจน์ cointegration | interpretation (ผู้เขียน) | Cell 42, Cell 53 |
| 8 | ทดสอบ Johansen trace test (`det_order=0, k_ar_diff=1`) บนระดับราคาดิบ (`Gold, Silver, Platinum`) ช่วง Train ได้ `rank = 1` (trace stat `33.4372 > 29.7961` ที่ 5%) · eigenvector ปรับฐาน Gold = 1 คือ `[Gold: 1.0000, Silver: −109.1640, Platinum: 2.4683]` ซึ่งตะกร้าระดับราคาผ่าน ADF ใน Train (`t = −4.3467, p = 0.0004`) · VECM (`deterministic="co"`) ให้ความเร็วการปรับตัว `α = [0.0026, 0.0001, −0.0082]` | fact | Cell 44–49 |
| 9 | notebook ไม่มีโค้ดคำนวณผลตอบแทนพอร์ตหรือ backtest จริง มีเพียงฟังก์ชันตัวอย่าง `cost_impact` ที่สมมติ `gross_return_pct = 12%`, เทรด `24` รอบ/ปี ที่ `5 bps` ต่อขา (4 ขาต่อรอบ = cost drag `4.80%`, เหลือสุทธิ `7.20%`) | fact | Cell 27, Cell 41 |
| 10 | **ข้อผิดพลาดทางมิติใน Cell 51 (การแปลง eigenvector เป็นจำนวนหน่วย):** `beta_series = [1.0000, −109.1640, 2.4683]` ประมาณจากระดับราคาดิบ (`Close Price`) จึงมีหน่วยเป็นจำนวนออนซ์อยู่แล้ว แต่โค้ด Cell 51 นำ `|beta| / sum(|beta|) × 1,000,000` ไปคิดเป็นมูลค่าดอลลาร์ (`Silver` ได้ `$969,206.64` หรือ 96.9% ของพอร์ต ส่วน `Gold` ได้ `$8,878.45`) แล้วหาร `latest_prices` ซ้ำอีกครั้ง ได้จำนวนหน่วยเพี้ยนเป็น `Gold +2.3844` ต่อ `Silver −21,504.7603` (อัตราส่วน `1 : −9,019` แทนที่จะเป็น `1 : −109.16` ตาม eigenvector) | interpretation (เรา) | Cell 47, Cell 50–51 |
| 11 | **จุดรั่วเล็กน้อยในโค้ด Kalman (Cell 36):** `initial_regression(y, x, n=60)` ใช้ข้อมูล 60 วันแรกหาค่าตั้งต้น แล้ววนลูปรัน Kalman ซ้ำตั้งแต่แถวที่ 0 ทับช่วง 60 วันเดิม (warm-up overlap ในช่วงต้น Train 2018) และในแต่ละแถวบันทึก `beta` ที่อัปเดตด้วยราคาวัน `t` แล้วคู่กับ `standardized residual` ที่เป็นค่าพยากรณ์ก่อนเห็นวัน `t` — ถ้านำไปเขียน backtest ต่อต้องจับคู่ `beta_t` กับผลตอบแทนวัน `t+1` และคิด P&L จากขาจริงตาม [[shcherbyna-2026-phantom-mean-reversion]] | interpretation (เรา) | Cell 36, Cell 41 |
| 12 | **ยืนยันความถูกต้องของ [[H-001]]:** การแยกความหมายใน Cell 19–20 ยืนยันว่าการประมาณ `b` จาก log return (`static_ret_ols`, `rolling_ret_ols_60d`) ใน `scripts/test_h001_hedge_ratio.py` ให้ค่าที่เป็นสัดส่วนเงินลงทุนไร้หน่วยอยู่แล้ว การแปลงเป็นน้ำหนักดอลลาร์ `1/(1+|b|)` และ `−b/(1+|b|)` คูณผลตอบแทนเปอร์เซ็นต์รายตัวจึงสอดคล้องทางมิติและไม่เกิดปัญหาหน่วยซ้ำแบบ Cell 51 | interpretation (เรา) | Cell 19–20, Cell 51 |

## ขัดหรือเสริมกับเอกสารอื่น
- เสริมและคลายปมของ [[marupanthorn-statistical-arbitrage-2025]]:
  - ตอบคำถามที่ค้างจากสไลด์ p. 13 vs p. 21: ในโค้ดจริง (Cell 25) ใช้รูปมาตรฐาน `Δε_t = α + λ ε_{t−1} + η_t` แล้วคำนวณ `half_life = −ln(2)/λ` ตรงกับ p. 21 (ยืนยันว่าสมการบนสไลด์ p. 13 พิมพ์คลาดเคลื่อน)
  - สไลด์ p. 19 เสนอ heuristic ประมาณ p-value ของ Johansen จากระยะห่างกับ critical value แต่ในโค้ดจริงของ notebook นี้ (Cell 45) ไม่ได้ใช้วิธีนั้น โดยเทียบ `trace_stats > critical_95` ตรงๆ แทน
- เชื่อมกับ [[shcherbyna-2026-phantom-mean-reversion]]: คำเตือนเรื่อง `Q` สูงเกินไปใน Cell 42 สอดคล้องกับผลใน Table 2 ของ Shcherbyna ที่พบว่าเมื่อ state noise `δ` ใหญ่เกิน ตัวกรอง Kalman จะไล่ตามราคาจน z-score ไม่ข้ามเกณฑ์เปิดเทรดเลย
- เสริม [[H-001]]: ยืนยันการใช้ `return beta` เป็นอัตราส่วนเงินลงทุน (dollar weight) โดยตรง ขณะที่เตือนว่าถ้าอนาคตทำ hypothesis สาย `price-level OLS / Johansen` ต้องคูณราคาเป็นมูลค่าดอลลาร์ต่อตะกร้าก่อน normalize gross exposure เพื่อไม่ให้เกิด bug แบบ Cell 51

## Open questions
- ไฟล์ CSV ต้นทางในโค้ด (`refinitiv_metals_daily_2018_2026.csv`, `refinitiv_thai_market_daily_2018_2026.csv`) ปรับ corporate actions / stock split ของหุ้นไทย (เช่น `DELTA` ที่แตกพาร์) อย่างไรใน Refinitiv `TRDPRC_1`
- ใน Cell 45 `coint_johansen` เกิด `ComplexWarning` จาก eigenvalue เชิงซ้อนใน `statsmodels` และตั้ง `det_order=0` ต่างจาก `VECM(..., deterministic="co")` ใน Cell 49 เล็กน้อย

## เกี่ยวข้องกับ
- สไลด์คู่กัน: [[marupanthorn-statistical-arbitrage-2025]] · [[marupanthorn-statistical-arbitrage-2025-explained]]
- concept: [[statistical-arbitrage]] · [[cointegration]] · [[mean-reversion]] · [[look-ahead-bias]]
- hypothesis: [[H-001]]
