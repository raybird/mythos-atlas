# 內容品質修復：未完成清單

更新日期：2026-12-31。逐頁查證紀錄在 `ledger.json`，書目複查紀錄在 `recheck.json`，排程 prompt 在 `scheduler-prompts.md`。

## 目前狀態

- 累計改寫 645 頁、撤下 223 頁。
- 文獻基準線 0；品質基準線 0。

## 尚未處理：已知可疑的頁面

查證別頁時發現，還沒查證或修改：

- `cultures/caucasian/comparisons/barastyr-underworld-comparison.md`
- `cultures/caucasian/comparisons/invulnerable-hero-weakness.md`
- `cultures/ainu/stories/sun-moon-swap.md`
- `cultures/sami/stories/maattarahkka-three-daughters.md`
- `cultures/phoenician/stories/伊什穆恩死而復活.md`

另外，沒有被任何一輪點名的舊頁面沒有逐頁查證過，不能視為可信。

## 查證的限度

- 最後一輪補寫的 20 篇分析文章，新增引文約 24 筆有開頁或搜尋確認，約 104 筆依撰寫模型的既有知識寫入，未核對原文。`ledger.json` 中標 `added` 的屬後者，請優先抽查章節與行號。
- 其他批次的原典章節，多數也依通行編次引用。
- 書目複查 491 筆確認的是書目存在且欄位正確，多數沒有逐頁核對書中是否支持正文。
- 不確定的點記在 `ledger.json` 各筆的 `unsure` 欄。

## 接手時要知道的事

- 查證規則見 `AGENTS.md`「書目必須查證後才能寫」。查不到就不要寫。
- WebSearch 額度用完時不可改用腳本查搜尋端點或封存服務。
- 回報「已達標」時要自己數字數：基準線內的頁面，檢查器不會報出缺口。
