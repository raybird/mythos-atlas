# 內容分層整理規劃

日期：2027-01-01。使用者同日決定：AI 模型自己建構的彙整發想文章，不列入來源考核。

## 兩層內容

| 層 | `layer` | 範圍 | 要求 |
|---|---|---|---|
| 資料層 | `sourced` | `cultures/*/index.md`、`gods/`、`stories/`、`themes/` | 要查證來源，頁面標出查證狀態 |
| 發想層 | `synthesis` | `analyses/`、`cultures/*/comparisons/` | 標示為 AI 彙整發想，不考核來源 |

發想層仍檢查格式、斷連結、亂碼、重複、篇幅，取消書目筆數下限。資料層不可拿發想層當來源。

## Frontmatter

frontmatter 之後的第一個非空行是 H1。每個內容頁開頭（各目錄的 `README.md`、`00-index.md` 除外）：

```yaml
---
type: story
culture: hittite
layer: sourced
verification: reviewed
verified_on: 2027-01-01
---
```

| 欄位 | 值 | 出現條件 |
|---|---|---|
| `type` | `culture`／`god`／`story`／`comparison`／`analysis`／`theme` | 必填，須與路徑相符 |
| `culture` | 文化目錄名 | `cultures/` 下必填，須與路徑相符 |
| `layer` | `sourced`／`synthesis` | 必填，須與 `type` 相符 |
| `verification` | `unverified`／`suspect`／`partial`／`reviewed` | 只有資料層，必填 |
| `verified_on` | `YYYY-MM-DD` | 只有 `partial`、`reviewed`，必填 |

- `unverified` 沒查過；`suspect` 已知可疑、尚未查；`partial` 查證過主要內容，仍有未核對的部分；`reviewed` 逐頁查證過，查證紀錄沒有留下未解的疑點，部分書目可能只確認存在。資料層各頁的限度見 `ledger.json`。
- 初次標示：`ledger.json` 判 fixed 的頁，`unsure` 為空標 `reviewed`，不為空標 `partial`；可疑清單優先標 `suspect`；其餘（含新的文化總覽）標 `unverified`。
- 標題不放進 frontmatter，一律取 H1，避免兩處不一致。
- 初次標示後，frontmatter 就是查證狀態的唯一依據；`ledger.json` 保留為歷次紀錄。

## 發想層的顯示

H1 下方加一行：

```markdown
> **AI 彙整發想：** 本文由 AI 模型歸納撰寫，未經來源查證，不是學術文獻。
```

書目標題一律是 `延伸閱讀（AI 列出，未查證）`，標題層級不變；查證紀錄保留在 `ledger.json`，不在頁面上另作區分。

## 執行步驟

1. 定規則：`AGENTS.md`、`references/citation-standard.md`、CI。
2. 加標示：腳本替全部內容頁加 frontmatter 與提示行。
3. 重做索引：清單、頁數、查證進度由 frontmatter 產生，CI 檢查是否過期；拿掉 `_catalog.json` 中沒人維護的 `gods`、`comparisons`、`_stories` 清單。
4. 資料層初篩：不上網，把未查的頁面分成可疑、重複、看來正常。
5. 分批查證：先查可疑頁，再查蘇美、波斯、約魯巴、馬雅。
6. 調整 Wukong 排程：分析排程改走發想層規則，深化排程維持嚴格查證。

第 1～3 步於 2027-01-01 開始；第 4 步之後另行決定。
