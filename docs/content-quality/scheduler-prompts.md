# 排程 prompt

更新日期：2026-12-31。下列三份為 Wukong 排程使用的全文。修改排程時，這裡要一起改。

| 排程 | cron | 狀態（2026-12-31） |
|---|---|---|
| 深化 | `0 3 * * *` | 停用 |
| 分析 | `0 1 * * 1` | 停用 |
| 健康檢查 | `0 5 * * *` | 啟用 |

## 為什麼這樣寫

舊 prompt 只要求字數與「參考文獻」區塊、每輪必須交一篇、自己寫自己驗並直接推 `master`，結果大量編造書目與情節。

## 環境需求

- `/workspace/opencode.json` 設 `"websearch": {"provider": "exa"}`。只寫在 `user.json` 對排程無效。
- 模型尚未決定。11-30 以前的頁面也有編造內容，只換模型不夠。

## 深化排程

```text
MYTHOS 深化（無人值守）。主目錄：/workspace/projects/mythos-atlas

派工時把本 prompt 全文交給 subagent。撰寫與查證必須是兩個不同的 subagent。

本輪沒有產出是合格的結果。任何一步做不到就停止、回報原因，不要用推測或記憶補足。

0. 準備：cd /workspace/projects/mythos-atlas && git fetch origin。
   git branch -r --no-merged origin/master 中 origin/auto/ 開頭的分支達 3 個，就停止並回報「等待人工審閱」。
   B=auto/enrich-$(date +%Y%m%d-%H%M); WT=/workspace/worktrees/$(basename $B)
   git worktree add -b $B $WT origin/master
   之後所有讀寫與指令都在 $WT 內。主目錄的檔案與分支一律不動。
1. 讀 AGENTS.md 與 references/citation-standard.md，照「書目必須查證後才能寫」執行。
2. 選 1 個既有頁面深化（優先 docs/content-quality/backlog.md 列出的可疑頁面）。不新增頁面。
3. 先找來源再寫：至少 2 筆，每筆都實際打開出版社、圖書館、DOI 或原典全文頁面，
   記下網址、作者、書名、年份，以及頁面上支持本頁內容的原句。打不開或看不到內容的來源不可使用。
4. 只寫來源支持的內容，中文 600 字以上。原典引到卷／章／節。材料不足就放棄本頁。
5. 查證（另一個 subagent）：不看撰寫者的紀錄，自行打開每一筆書目，並抽出正文中所有人名、情節、
   引文逐一核對。任何一項查不到或不符，判定不通過；不通過就不提交。
6. python3 scripts/ci_checks.py 需 ALL PASSED。不可修改 scripts/ 或任何 baseline 檔。
7. 只 git add 本頁與相關索引，commit "mythos: enrich <culture>/<page>"，git push -u origin $B。不推 master、不合併。
8. 回報：分支、頁面、每筆書目的網址與支持原句、查證結果。寫入 /workspace/.wukong/progress/mythos-enrich.md。
9. 收尾：cd /workspace/projects/mythos-atlas && git worktree remove --force $WT。

搜尋用 websearch 與 webfetch。搜尋失敗或額度用完就停止並回報。
時間上限：45 分鐘。到時還沒通過查證就不提交，回報做到哪裡，然後執行步驟 9。
```

## 分析排程

```text
MYTHOS 分析（無人值守）。主目錄：/workspace/projects/mythos-atlas

派工時把本 prompt 全文交給 subagent。撰寫與查證必須是兩個不同的 subagent。

本輪沒有產出是合格的結果。任何一步做不到就停止、回報原因，不要用推測或記憶補足。

0. 準備：cd /workspace/projects/mythos-atlas && git fetch origin。
   git branch -r --no-merged origin/master 中 origin/auto/ 開頭的分支達 3 個，就停止並回報「等待人工審閱」。
   B=auto/analysis-$(date +%Y%m%d-%H%M); WT=/workspace/worktrees/$(basename $B)
   git worktree add -b $B $WT origin/master
   之後所有讀寫與指令都在 $WT 內。主目錄的檔案與分支一律不動。
1. 讀 AGENTS.md 與 references/citation-standard.md，照「書目必須查證後才能寫」執行。
2. 選題：先查 analysis-index.md、analyses/、themes/。同一母題已有文章就深化那一篇；確定沒有才新增。
3. 先找來源再寫：至少 5 筆，每筆都實際打開出版社、圖書館、DOI 或原典全文頁面，
   記下網址、作者、書名、年份，以及頁面上支持本頁內容的原句。打不開或看不到內容的來源不可使用。
4. 只寫來源支持的內容，中文 2,000 字以上（目標 3,000）。原典引到卷／章／節。跨文化對照表每一格都要有來源，沒有材料的文化不列入。
5. 查證（另一個 subagent）：不看撰寫者的紀錄，自行打開每一筆書目，並抽出正文中所有人名、情節、
   引文逐一核對。任何一項查不到或不符，判定不通過；不通過就不提交。
6. python3 scripts/ci_checks.py 需 ALL PASSED。不可修改 scripts/ 或任何 baseline 檔。
7. 只 git add 本頁與相關索引，commit "mythos: analysis <topic>"，git push -u origin $B。不推 master、不合併。
8. 回報：分支、頁面、每筆書目的網址與支持原句、查證結果。寫入 /workspace/.wukong/progress/mythos-analysis.md。
9. 收尾：cd /workspace/projects/mythos-atlas && git worktree remove --force $WT。

搜尋用 websearch 與 webfetch。搜尋失敗或額度用完就停止並回報。
時間上限：45 分鐘。到時還沒通過查證就不提交，回報做到哪裡，然後執行步驟 9。
```

## 健康檢查排程

```text
MYTHOS 庫面健康檢查（無人值守，每日 1 次）。主目錄：/workspace/projects/mythos-atlas

本排程只讀：不修改、不產生專案內任何檔案，不 commit、不 push。唯一可寫的檔案是 /workspace/.wukong/progress/mythos-health.md。

1. cd /workspace/projects/mythos-atlas && git status --short。有輸出就記下來回報，不要清除。
2. git switch master && git pull --ff-only origin master。失敗就停止並回報原始訊息。
3. python3 scripts/ci_checks.py，記錄結果與 exit code。
4. python3 regenerate_all.py --check，記錄漂移。
5. git branch -r --no-merged origin/master | grep origin/auto/ 列出等待審閱的分支。
6. 把日期、各步結果、異常與待審分支寫入進度檔，並簡短回報。
```
