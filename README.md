# Life Design Compass｜人生設計指南針

`life-design-compass` 是一個以正體中文（臺灣）運作的 Agent Skill，將人生設計做成多輪、可迭代的對話流程。它不替人預測命運，也不把使用者塞進職業類型；它先陪使用者看清現況、重構卡點、辨認工作觀／人生觀與能量模式，再生成三個同等地位的五年版本，最後用低成本原型取得真實世界的資訊。

本專案受 Stanford Life Design Lab 的 Designing Your Life 公開課程與資源啟發，並以 Agent Skills 的 `SKILL.md` 結構封裝。它是獨立的教育性改編，不是 Stanford、d.school、Bill Burnett、Dave Evans 或任何相關機構的官方產品、授權課程或認證服務。

[使用說明](SKILL.md) · [參考資料](references) · [工具程式](scripts) · [測試](tests)

## 先試 15 分鐘，幾天後再接著聊

直接把這句貼給已啟用人生設計指南針的助理。

> 我想知道自己喜不喜歡教學。只想先花 15 分鐘、0 元，不公開作品。請陪我設計一個小嘗試，最後給我回顧接續卡。

約好行動後，把[回顧接續卡](templates/return-card.md)複製到私人筆記。下次開新對話，貼回卡片並加一句近況。以下為跨年範例，請換成自己約好的日期。還沒決定就寫「待定」。

```text
請用人生設計指南針接續回顧，一次只問我一件事。
我想試試講清楚一個步驟。2026-12-31 晚餐後用 15 分鐘寫三句教學。
上限 0 元，不公開，2027-01-04 回顧。當時尚未觀察。
這次我寫了兩句，找例子很投入，但不想花時間排版。
```

沒開始也能回來，只要把最後一句換成「我還沒動手，這週只有 5 分鐘」。助理會從近況接續。你可以隨時暫停，不必補完問卷。請自行保存卡片，跨對話記憶和主動提醒都沒有保證。

## 核心特色

- 使用正體中文與臺灣慣用語，避免中國用語與生硬翻譯腔。
- 一次只問一個主問題，維持「問 → 答 → 簡短回饋 → 下一題」的節奏。
- 分辨重力事實、結構限制與可設計問題，不把所有困境都歸咎於心態。
- 以健康、工作、玩樂、愛四儀表板看清現況。
- 建立工作觀、人生觀與兩者之間的指南針。
- 從心流、投入感與能量回饋找方向，不要求先找到「熱情」。
- 生成三個地位平等的五年奧德賽計畫，而不是一個正解加兩個備胎。
- 把選中的未知數落成訪談、體驗或小作品原型。
- 素材充足後可產出 8,000–12,000 字的《個人人生設計藍圖》。
- 內建危機、安全、高風險決策與結構性限制的邊界。

## 目錄

```text
life-design-compass/
├── .gitignore
├── SKILL.md
├── README.md
├── LICENSE
├── NOTICE.md
├── CHANGELOG.md
├── VALIDATION.md
├── MANIFEST.json
├── references/
│   ├── method.md
│   ├── interview-guide.md
│   ├── safety-and-boundaries.md
│   ├── zh-TW-style.md
│   └── research-notes.md
├── templates/
│   ├── session-state.yaml
│   ├── life-dashboard.md
│   ├── good-time-journal.md
│   ├── odyssey-plan.md
│   ├── prototype-card.md
│   ├── return-card.md
│   └── blueprint-outline.md
├── evals/
│   ├── README.md
│   └── evals.json
├── scripts/
│   ├── validate_skill.py
│   └── package_skill.py
└── tests/
    └── test_validate_skill.py
```

## 安裝

將整個資料夾放進支援 Agent Skills 的 skills 目錄。常見位置：

```bash
~/.agents/skills/life-design-compass/
~/.claude/skills/life-design-compass/
~/.cursor/skills/life-design-compass/
```

也可在放入 Git 儲存庫後使用通用 CLI：

```bash
npx skills add https://github.com/voidful/life-design-compass --skill life-design-compass
```

不同執行環境的路徑與重新載入方式可能不同，請以該產品文件為準。

## 使用範例

```text
用人生設計指南針陪我想清楚要不要離開目前的工作。不要一次問很多題。
```

```text
我已經做了兩週能量紀錄，請用 life-design-compass 幫我找模式，再做三個五年版本。
```

```text
把我們前面的對話整理成《個人人生設計藍圖》，但不要替我做決定，也不要捏造缺少的資訊。
```

```text
我只想先把「我一定要創業才算成功」這個卡點重新定義，不要走完整流程。
```

## 正體中文（臺灣）規範與第二道校對

本 skill 依 [`voidful/localization-tw`](https://github.com/voidful/localization-tw) 校準正體字、臺灣慣用詞、技術用語與全形標點，並把必要規則收在 [`references/zh-TW-style.md`](references/zh-TW-style.md)。它不是執行時的必要依賴。

本 skill 的結構與品質門檻也參考了 [`voidful/michelin`](https://github.com/voidful/michelin) 的做法。若同時安裝 Michelin，可在藍圖完成後做第二道語氣校對：

```text
先用 life-design-compass 完成人生設計藍圖，再用 michelin 只檢查正體中文（臺灣）語氣、模板感與事實漂移；不要改變使用者的經歷、數字與結論。
```

安裝 Michelin：

```bash
npx skills add https://github.com/voidful/michelin --skill michelin
```

## 本機驗證

只使用 Python 標準函式庫：

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

封裝前，請把個人紀錄留在儲存庫外。內建工具與 Git 忽略規則也排除 `.private/`、`*.local.md`、`*.local.yaml`、`*.local.yml`。一般 Markdown 或 YAML 檔仍會放進 ZIP。保留原始空白範本，不要把私密內容寫回範本。

建立版本化 ZIP 與 SHA-256 校驗檔時請執行下列指令。

```bash
python3 scripts/package_skill.py
# 輸出至 dist/life-design-compass-<version>.zip
```

## 設計邊界

這是一個反思與行動設計工具，不是心理治療、醫療診斷、職業測驗、法律意見或財務建議。遇到立即危險、自傷／他傷風險或無法維持基本安全時，應暫停人生設計流程，優先連結所在地緊急服務、可信任的人與合格專業支持。

## 授權

原創程式碼與文字以 MIT License 釋出。Stanford、Designing Your Life、d.school、Life Design Lab、Odyssey Plan 及其他名稱可能是各權利人的商標或受保護名稱；本專案不主張其權利。請見 [NOTICE.md](NOTICE.md)。
