# 研究來源與取捨

最後查核：2026-07-20

這份 skill 是依公開來源與使用者提供的需求重新撰寫的獨立教育性工具。它不是官方教材的逐字轉錄，也不主張代表 Stanford Life Design Lab 的完整課程。

## 1. Stanford Life Design Lab：Designing Your Life 課程

來源：

- https://lifedesignlab.stanford.edu/dyl

公開課程頁指出：

- 課程以 design thinking 處理人生與職涯這類「wicked problem」。
- 主題包含工作觀與世界／人生觀整合、構想方法、平衡與能量、以及生活各面向的原型。
- 課程以體驗、反思、討論、導師／教練與行動為主。
- 核心成果包含一份聚焦未來 3 至 5 年的 Odyssey Plan。
- 設計思維強調以原型、回饋與迭代來學習；從「你目前所在的位置」開始，而不是要求先知道熱情或終身答案。
- 頁面也提到資訊訪談與 Odyssey Plan 是主要作業。

本 skill 因此採用：

- 「你在這裡」起點。
- 工作觀／人生觀指南針。
- 平衡與能量盤點。
- 多方案構想。
- 訪談、體驗與作品原型。
- 把步驟視為學習而非成敗判決。

## 2. Stanford Life Design Lab：公開資源

來源：

- https://lifedesignlab.stanford.edu/resources

公開資源頁提供：

- Odyssey Planning 影片與線上模組。
- Designing Your Career 影片與線上模組。
- Prototyping Your Life 等相關公開內容。

本 skill 沒有複製這些教材，而是把「替代未來、職涯尋路與原型」整理成對話工作流。

## 3. 官方 Designing Your Life Workbook 頁面

來源：

- https://designingyour.life/designing-your-life-workbook/

該頁列出的工具包含：

- Health／Work／Play／Love Dashboard。
- Lifeview、Workview 與 Life Design Compass。
- Good Time Journal，用來記錄能量與投入。
- Mind mapping，用來擴大選項。
- Odyssey Plans，用來構想不同未來。
- Life Design Interviews。

本 skill 的四儀表板、指南針、能量紀錄、三個版本與訪談原型，對應這些公開列出的工具；具體措辭、順序、模板與安全規則為本專案自行撰寫。

## 4. 官方 Designing Your Life 公開工作坊頁面

來源：

- https://designingyour.life/dyl-for-everyone/

該頁描述的公開活動包含：辨認並重構失效信念、提高對現況的覺察、處理平衡與能量、生成三個可能未來，以及用小實驗原型最有吸引力的部分。

本 skill 因此把「重構卡點 → 三個奧德賽 → 小實驗」設為核心流程。

## 5. Stanford Life Design Lab：公平與包容

來源：

- https://lifedesignlab.stanford.edu/ei-working-group

該頁提到：

- 讓使用者反思身分與 lived experience 如何影響人生設計。
- 修改 Workview／Worldview 題目，以更直接處理可能出現的焦慮。
- Life Design Sketches 提供更有結構的替代格式，並承認不能改變的結構與限制，同時探索選項。

本 skill 因此明確區分重力事實、結構限制與可設計問題，並禁止把歧視、貧窮、照顧、障礙或制度門檻簡化為個人心態。

## 6. 心流與正向心理學的支持性鏡頭

來源：

- APA Dictionary of Psychology：Flow，https://dictionary.apa.org/flow
- University of Pennsylvania Positive Psychology Center：PERMA Profiler，https://ppc.sas.upenn.edu/resources/questionnaires-researchers/perma-profiler
- Designing Your Life：Energy Maps，https://designingyour.life/insights/find-your-flow-with-energy-maps/

取捨：

- 本 skill 只把 flow 當作回顧投入、挑戰、回饋與能量的線索，不把它當臨床診斷或精密測量。
- PERMA 的正向情緒、投入、關係、意義與成就可作為補充觀察，但不以測驗分數替使用者定義幸福。
- 健康被保留為獨立且優先的條件。

## 7. Agent Skills 格式

來源：

- https://agentskills.io/specification
- https://github.com/anthropics/skills

公開規格要求：

- 一個 skill 至少是一個資料夾與其中的 `SKILL.md`。
- `SKILL.md` 以 YAML frontmatter 開始。
- `name` 與 `description` 是必要欄位；可加入 `license`、`compatibility` 與 `metadata`。
- 可用 `references/`、`scripts/`、`assets/` 等資料夾做漸進式揭露。

本專案依此格式建立，並把方法、訪談、安全、語言與模板拆成獨立檔案。

## 8. `voidful/michelin` 與 `voidful/localization-tw` 的封裝及在地化參考

來源：

- https://github.com/voidful/michelin
- https://github.com/voidful/localization-tw

這兩個專案分別示範：

- Michelin 使用完整 frontmatter 與版本 metadata，並把主工作流程放在 `SKILL.md`、細節放進 `references/`。
- Michelin 明確定義模式、品質門檻、輸出合同與不可做事項。
- localization-tw 明確整理正體字、臺灣慣用詞、技術用語與全形標點。
- 兩者都重視語域一致與可追溯的規則。

本 skill 借鏡 Michelin 的封裝方式與品質門檻，也依 localization-tw 校準正體字、臺灣慣用詞與全形標點；方法、內容、範例與程式碼皆為獨立撰寫，兩者都不是必要依賴。

## 9. 使用者提供需求的整合

使用者提供的圖片需求中特別強調：

- 一次只問一個問題。
- 蘇格拉底式追問。
- 溫暖但能指出自我設限與言行落差。
- 分辨重力問題與可設計問題。
- 四儀表板、工作觀／人生觀、心流與能量。
- 三個五年版本及低成本原型。
- 素材足夠後輸出詳細《個人人生設計藍圖》。

這些要求已被轉化為可重複執行的對話合同、狀態欄位、模板、評測與安全門檻。

## 10. 著作權與商標取捨

- 方法名稱與公開概念僅用於描述與相容性，不代表官方授權。
- 未複製書籍、工作簿或付費課程的大段文字、表格或圖像。
- 所有模板、提示語、評測與說明均以原創表達重新撰寫。
- 使用本 skill 的人仍應尊重原始教材、商標、授權與當地法律。
