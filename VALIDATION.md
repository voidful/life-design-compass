# 驗證紀錄

最後執行日期：2026-12-27

## 已執行

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
python3 scripts/package_skill.py
```

執行結果：結構檢查通過，單元測試 8／8 通過，使用相同來源與日期重複封裝所得 ZIP 完全一致。

本機驗證涵蓋：

- `SKILL.md` YAML frontmatter、名稱與說明長度。
- 必要檔案與 Markdown 相對連結。
- `evals/evals.json` 結構與案例識別碼。
- 正體中文（臺灣）高風險詞彙檢查。
- `MANIFEST.json` 檔案清單與 SHA-256。
- Python 語法、單元測試與可重現 ZIP 封裝。

另以本機 Codex skill-creator 的 quick_validate.py 檢查技能格式。相容性敘述保留在 metadata.compatibility，避免舊版檢查器拒絕最外層欄位。以虛構筆記重建 ZIP，確認私人目錄和指定的本機副檔名未進入封裝與清單。

新增的五個接續案例供實際對話評估。結構測試僅確認案例與範本完整，無法證明每個助理都能正確接續。

## 未宣稱的事項

這份紀錄只代表本儲存庫內建檢查通過，不等同 Stanford、Agent Skills 規格維護者或任何第三方的官方認證。若執行環境可使用官方 validator，仍應另外執行並保留輸出。
