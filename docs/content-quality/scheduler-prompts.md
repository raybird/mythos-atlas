# 排程 prompt 修訂稿

撰寫日期：2026-12-31。狀態：同日已套用到 Wukong 排程（深化、分析重建後停用；中午故事組合已刪除）。

## 舊 prompt 的問題

1. 只要求 300～500 字、有「參考文獻」區塊，沒要求查證書目。
2. 每輪必須交出一篇，做不到時只能編。
3. 「選頁數最少的文化」把產出推向材料最少的題目。
4. 分析排程限制最多 3 次搜尋，10 分鐘後停止研究。
5. 自己寫、自己驗、直接推 master。

## 建議的排程配置

| 排程 | 建議 | cron |
|---|---|---|
| 深化 | 換用下方 prompt | `0 3 * * *`（每日 1 次） |
| 分析 | 換用下方 prompt | `0 1 * * 1`（每週 1 次） |
| 中午故事組合 | 刪除：和分析排程寫同一個資料夾，容易重題 | — |
| 健康檢查 | 維持現狀 | 不變 |

## 啟用前要先完成

- `fix/content-quality` 合併到 `master`。否則排程拿到的是舊內容與舊的 CI。
- 容器裡能搜尋：已完成。`/workspace/opencode.json` 設 `"websearch": {"provider": "exa"}`，2026-12-31 經排程路徑實測成功。只寫在 `user.json` 對排程無效。
- 決定模型。內容失真從預設模型換成 nemotron-3.5-super 開始；11-30 以前的頁面也有編造內容，只換回模型不夠。

## 深化排程

```text
MYTHOS 深化（無人值守）。專案：/workspace/projects/mythos-atlas

派工時把本 prompt 全文交給 subagent。撰寫與查證必須是兩個不同的 subagent。

本輪沒有產出是合格的結果。任何一步做不到就停止、回報原因，不要用推測或記憶補足。

0. 準備：git status --short 有輸出就停止並回報，不要提交或清除。執行 git fetch origin。
   git branch -r --no-merged origin/master 中 origin/auto/ 開頭的分支達 3 個，就停止並回報「等待人工審閱」。
   git switch -c auto/enrich-$(date +%Y%m%d-%H%M) origin/master
1. 讀 AGENTS.md 與 references/citation-standard.md，照「書目必須查證後才能寫」執行。
2. 選 1 個既有頁面深化（優先 docs/content-quality/backlog.md 列出的項目）。不新增頁面。
3. 先找來源再寫：至少 2 筆，每筆都實際打開出版社、圖書館、DOI 或原典全文頁面，
   記下網址、作者、書名、年份，以及頁面上支持本頁內容的原句。打不開或看不到內容的來源不可使用。
4. 只寫來源支持的內容，中文 600 字以上。原典引到卷／章／節。材料不足就放棄本頁。
5. 查證（另一個 subagent）：不看撰寫者的紀錄，自行打開每一筆書目，並抽出正文中所有人名、情節、
   引文逐一核對。任何一項查不到或不符，判定不通過；不通過就不提交。
6. python3 scripts/ci_checks.py 需 ALL PASSED。不可修改 scripts/ 或任何 baseline 檔。
7. 只 git add 本頁與相關索引，commit "mythos: enrich <culture>/<page>"，git push -u origin HEAD。
   不推 master、不合併。
8. 回報：分支、頁面、每筆書目的網址與支持原句、查證結果。寫入 /workspace/.wukong/progress/mythos-enrich.md。
```

## 分析排程

與深化排程相同，只換下列步驟：

```text
分支名稱：auto/analysis-$(date +%Y%m%d-%H%M)；commit "mythos: analysis <topic>"；
進度檔 /workspace/.wukong/progress/mythos-analysis.md。
2. 選題：先查 analysis-index.md、analyses/、themes/。同一母題已有文章就深化那一篇；確定沒有才新增。
3. 至少 5 筆來源，查法同上。
4. 中文 2,000 字以上（目標 3,000）。跨文化對照表每一格都要有來源；沒有材料的文化不列入。
```

時間上限：45 分鐘。到時還沒通過查證，就不提交，用 git stash push -u -m <分支名> 收起草稿並回報。
