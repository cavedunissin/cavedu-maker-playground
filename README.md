# CAVEDU Maker Playground

設計得出來、做得出來、用得久、修得好。暖橘／琥珀＋牛皮紙工坊風。
**38 個互動 labs**（機構、電路、感測控制、設計製造、產品人因、專題整合）
＋ **24 個天馬行空專題**（穿戴服裝、道具紙藝、好玩遊戲、家裡小幫手、戶外移動、音樂互動，每類 4 個）。
每 lab 至少 2 個真控制項、即時量化回饋、一個要打破的誤解、教師提問、可複製 AI prompt、材料與安全提醒。
專題為原創台灣教室版：賣點、對應 labs、難度／預算 NT$／時間、台灣買得到的材料、做法大綱、安全與變體。
分類靈感來源：MAKE: Magazine（makezine.com）作品導向分類，未搬用其圖文。
對象：國小高年級以上、教師、Maker 入門。純 HTML/CSS/JS、無 build、無 API Key、零外部 CDN，離線可跑。

四站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)｜[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)｜[AI 素養](https://cavedunissin.github.io/cavedu-ai-literacy-playground/)

## 本機開啟

```bash
python3 -m http.server 8000
# 開 http://localhost:8000
```

重新產生全部靜態檔（資料驅動、產出一致）：`python3 generate.py`

## Labs 清單（共 38 個）

### 機構與運動

- 四連桿機構：桿長決定軌跡 — `labs/four-bar-linkage.html`
- 齒輪比與扭力：快與力只能換 — `labs/gear-ratio-torque.html`
- 凸輪與從動件：旋轉變升降 — `labs/cam-follower.html`
- 滑輪組省力：省力不省功 — `labs/pulley-system.html`
- 彈簧儲能發射：射程與安全距離 — `labs/spring-launcher.html`
- 桁架結構載重：斜撐才是主角 — `labs/truss-load.html`
- 摺紙工程與三浦摺疊：一拉就展開 — `labs/origami-miura.html`

### 電路與電子

- LED 電阻計算：歐姆定律保命 — `labs/led-resistor.html`
- 串聯並聯：一顆壞掉會怎樣 — `labs/series-parallel.html`
- 分壓與感測器：把世界變電壓 — `labs/voltage-divider-sensor.html`
- PWM 調光調速：用開關騙眼睛 — `labs/pwm-dimming.html`
- 電池容量與續航：mAh 不是全部 — `labs/battery-runtime.html`
- 短路與保護診斷：保險絲救全家 — `labs/short-circuit-protection.html`
- ADC 與 DAC：類比和數位的翻譯官 — `labs/adc-dac.html`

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

## 天馬行空專題牆（共 24 個，入口 `projects.html`）

### 穿戴服裝（靈感：https://makezine.com/projects?_sft_category=wearables）

- 發光書包 — `projects/glow-backpack.html`（入門／NT$150–350／1–2 小時）
- LED 牛仔外套 — `projects/led-denim-jacket.html`（進階／NT$400–900／3–5 小時）
- 心跳燈手環 — `projects/heartbeat-bracelet.html`（進階／NT$350–800／2–3 小時）
- 變色雨傘 — `projects/color-umbrella.html`（入門／NT$200–450／1.5–2.5 小時）

### 道具紙藝（靈感：https://makezine.com/projects?_sft_category=paper-crafts）

- 紙箱太空艙控制面板 — `projects/cardboard-spaceship-panel.html`（入門／NT$100–300／2–3 小時）
- 紙板吉他 — `projects/cardboard-guitar.html`（入門／NT$50–150／1 小時）
- 感應紙燈籠 — `projects/sensor-paper-lantern.html`（進階／NT$250–550／2 小時）
- 紙箱機器人裝 — `projects/cardboard-robot-costume.html`（入門／NT$100–250／2–4 小時）

### 好玩遊戲（靈感：https://makezine.com/projects?_sft_category=fun-games）

- 嚇人糖果盒 — `projects/scare-candy-box.html`（進階／NT$200–450／2–3 小時）
- 無用機器 — `projects/useless-machine.html`（進階／NT$300–650／2–3 小時）
- 魯布戈德堡連鎖裝置 — `projects/rube-goldberg.html`（挑戰／NT$100–400／4–8 小時）
- 彈珠台計分器 — `projects/pinball-scorer.html`（進階／NT$350–750／3–4 小時）

### 家裡小幫手（靈感：https://makezine.com/projects?_sft_category=home）

- 會說話的植物 — `projects/talking-plant.html`（進階／NT$300–700／2–3 小時）
- 寵物自動餵食器 — `projects/pet-feeder.html`（挑戰／NT$500–1,200／4–6 小時）
- 鑰匙遺失提醒器 — `projects/key-finder.html`（進階／NT$350–800／2–3 小時）
- 冰箱門警報 — `projects/fridge-alarm.html`（入門／NT$150–400／1–2 小時）

### 戶外移動（靈感：https://makezine.com/）

- 太陽能小車 — `projects/solar-car.html`（入門／NT$250–600／2 小時）
- 風力小屋燈 — `projects/wind-lantern.html`（進階／NT$300–700／3 小時）
- 紙飛機發射器 — `projects/paper-plane-launcher.html`（入門／NT$80–200／1 小時）
- 自行車方向燈背心 — `projects/bike-signal-vest.html`（進階／NT$300–650／2–3 小時）

### 音樂互動（靈感：https://makezine.com/category/craft/?post_type=projects&category_name=music）

- 水果鋼琴 — `projects/fruit-piano.html`（入門／NT$200–500／1.5 小時）
- 感光雷射豎琴 — `projects/light-harp.html`（挑戰／NT$450–1,000／3–5 小時）
- 敲擊鼓墊 — `projects/drum-pad.html`（進階／NT$300–700／2–3 小時）
- 聲控檯燈 — `projects/voice-lamp.html`（進階／NT$300–650／2 小時）

## 結構

- `index.html`：首頁 Hero 大數字（labs 與專題分開標示）、專題牆入口、lab 分類篩選與搜尋
- `labs/<slug>.html`：每 lab 獨立頁（互動 panel 與大數字 metrics 在前，教師提問／AI prompt 摺疊）
- `projects.html`：專題牆卡片＋分類篩選＋搜尋
- `projects/<slug>.html`：每專題獨立頁
- `assets/lab.css`、`assets/lab.js`：共用樣式與繪圖/控制項 helper
- `generate.py`：產生器（lab／專題資料與計算邏輯都在裡面）
