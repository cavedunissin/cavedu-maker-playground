# CAVEDU Maker Playground

設計得出來、做得出來、用得久、修得好。把機構、電路、感測控制、設計製造、產品人因與專題整合，
做成瀏覽器裡就能玩的模擬 lab：每 lab 至少 2 個真控制項、即時量化回饋、一個要打破的誤解、
教師提問、可複製 AI prompt（點名該頁真實控制項）、真的動手做的材料清單與安全提醒。
對象：國小高年級以上、教師、Maker 入門。純 HTML/CSS/JS、無 build、無 API Key、零外部 CDN，離線可跑。

姊妹站：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)｜[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)｜[AI 素養](https://cavedunissin.github.io/cavedu-ai-literacy-playground/)

## 本機開啟

```bash
python3 -m http.server 8000
# 開 http://localhost:8000
```

重新產生全部靜態檔（資料驅動、產出一致）：`python3 generate.py`

## Labs 清單（共 36 個）

### 機構與運動

- 四連桿機構：桿長決定軌跡 — `labs/four-bar-linkage.html`
- 齒輪比與扭力：快與力只能換 — `labs/gear-ratio-torque.html`
- 凸輪與從動件：旋轉變升降 — `labs/cam-follower.html`
- 滑輪組省力：省力不省功 — `labs/pulley-system.html`
- 彈簧儲能發射：射程與安全距離 — `labs/spring-launcher.html`
- 桁架結構載重：斜撐才是主角 — `labs/truss-load.html`

### 電路與電子

- LED 電阻計算：歐姆定律保命 — `labs/led-resistor.html`
- 串聯並聯：一顆壞掉會怎樣 — `labs/series-parallel.html`
- 分壓與感測器：把世界變電壓 — `labs/voltage-divider-sensor.html`
- PWM 調光調速：用開關騙眼睛 — `labs/pwm-dimming.html`
- 電池容量與續航：mAh 不是全部 — `labs/battery-runtime.html`
- 短路與保護診斷：保險絲救全家 — `labs/short-circuit-protection.html`

### 感測與控制

- 超音波距離與盲區：量不到的地方 — `labs/ultrasonic-blind-zone.html`
- 門檻與遲滯：消除開關抖動 — `labs/threshold-hysteresis.html`
- PID 入門：調參不是玄學 — `labs/pid-control.html`
- 伺服馬達角度：脈寬與扭力 — `labs/servo-angle.html`
- H 橋與馬達方向：四個開關的邏輯 — `labs/h-bridge-motor.html`
- 開迴路 vs 閉迴路：擾動下見真章 — `labs/open-vs-closed-loop.html`

### 設計與製造

- 公差與配合：太緊太鬆都不行 — `labs/tolerance-fit.html`
- 雷射切割 Kerf：切縫吃掉的尺寸 — `labs/laser-kerf.html`
- 3D 列印方向：印得出來不等於堅固 — `labs/print-orientation.html`
- 材料選擇：最硬不一定最好 — `labs/material-selection.html`
- 展開圖設計：盒子不只是六個面 — `labs/box-net-design.html`
- BOM 成本估算：材料費只是冰山 — `labs/bom-cost.html`

### 產品與使用者

- 人因尺寸：手的大小決定設計 — `labs/ergonomics-size.html`
- 無障礙開關：讓每個人都能操作 — `labs/accessible-switch.html`
- 防呆設計：讓錯誤裝不進去 — `labs/poka-yoke.html`
- 原型迭代 A/B：用數據選版本 — `labs/prototype-ab.html`
- 使用者測試：觀察勝過詢問 — `labs/user-testing.html`
- 可維修設計：拆得開才用得久 — `labs/repairable-design.html`

### 專題整合與永續

- 桌面小車整合：全系統一起算 — `labs/desktop-car.html`
- 自動澆水系統：水與電的預算 — `labs/auto-watering.html`
- 橋樑挑戰預算：載重除以成本 — `labs/bridge-budget.html`
- 小屋能源預算：日夜平衡 — `labs/tiny-house-energy.html`
- 廢料再利用配對：廢料是放錯位置的材料 — `labs/scrap-reuse.html`
- 專題展示檢查：好作品也要講得好 — `labs/project-showcase.html`

## 結構

- `index.html`：首頁，lab 數字由 JS 清單自動計算，含分類篩選與搜尋
- `labs/<slug>.html`：每 lab 獨立頁
- `assets/lab.css`、`assets/lab.js`：共用樣式與繪圖/控制項 helper
- `generate.py`：產生器（lab 資料與各 lab 計算邏輯都在裡面）
