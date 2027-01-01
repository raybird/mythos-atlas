# Mythos Atlas — AI 協作指南

## 核心原則

- 所有文化條目必須提供：創世神話、洪水傳說、神系、核心母題、跨文化平行、重要故事
- 跨文化平行需標註具體對應關係（以 ↔ 連接）
- 資料層的每條資料必須引用原始文獻或口傳傳統來源
- 語言使用繁體中文，英文名稱括號標註
- **內容必須是真實、有深度的神話學研究，而非模板生成的空殼文字**

## 兩層內容

| 層 | `layer` | 範圍 | 要求 |
|---|---|---|---|
| 資料層 | `sourced` | `cultures/*/index.md`、`gods/`、`stories/`、`themes/` | 要查證來源，頁面標出查證狀態 |
| 發想層 | `synthesis` | `analyses/`、`cultures/*/comparisons/` | 標示為 AI 彙整發想，不考核來源 |

資料層不可拿發想層當來源。

### Frontmatter

每個內容頁開頭（`README.md`、`00-index.md` 除外）：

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
| `culture` | 文化目錄名 | `cultures/` 下必填 |
| `layer` | `sourced`／`synthesis` | 必填，須與 `type` 相符 |
| `verification` | `unverified`／`suspect`／`partial`／`reviewed` | 只有資料層，必填 |
| `verified_on` | `YYYY-MM-DD` | 只有 `partial`、`reviewed`，必填 |

`unverified` 沒查過；`suspect` 初篩或查證別頁時看出可疑、尚未查證（初篩的可疑之處見 `docs/content-quality/triage.json`）；`partial` 查證過主要內容，仍有未核對的部分；`reviewed` 逐頁查證過，查證紀錄沒有留下未解的疑點（部分書目可能只確認存在）。資料層各頁的限度見 `docs/content-quality/ledger.json`。

標題一律取 H1；frontmatter 之後的第一個非空行必須是 H1。檔名不可含 `|`。

- 新頁面自己寫 frontmatter；新的資料層頁面沒查證就填 `unverified`。
- 查證一頁後更新 `verification` 與 `verified_on`。
- 新增、改名、刪除頁面，或改了 H1、frontmatter 後，執行 `python3 scripts/build_indexes.py --write`。目錄 README 只有 `<!-- INDEX_START -->`／`<!-- INDEX_END -->` 之間會被改寫，手寫內容放在標記外。

### 發想層的提示行

H1 下方加一行：

```markdown
> **AI 彙整發想：** 本文由 AI 模型歸納撰寫，未經來源查證，不是學術文獻。
```

列書目不是必要的；要列就用標題 `## 延伸閱讀（AI 列出，未查證）`，不可用「參考文獻」等一般書目標題。

## 擴充方向優先級

1. **深化既有條目**: 查證並改寫標示 `suspect`、`unverified` 的資料層頁面，做法見 `docs/content-quality/verify-brief.md`
2. **新分析文章**: 在 `analyses/` 中撰寫跨文化比較文章（發想層：含具體神話情節與跨文化對照表）
3. **新文化**: 補充目前缺失的 major 文明，需在 `_catalog.json` 中完整定義條目
4. **新主題**: 關注尚未覆蓋的跨文化母題
5. **文獻索引**: 在 `references/` 中建立學術書目與原始文獻索引

## ⚠️ populate.py 已棄用（不建議使用）

`populate.py` 的 `--mode new` 與 `--mode enrich` 產生的內容是**模板空殼**（如「宙斯是希臘神話中的神祇」）。**不要使用 populate.py 來生成內容。**

唯一適合使用 populate.py 的場合：
- `--mode ref`：快速更新 `references/` 中的跨文化參照矩陣與母題索引
- `--mode analyze`：僅在需要建立新分析文章的空白骨架時作爲起點（之後必須手動重寫填充）

## ✅ 推薦工作流程：查證後改寫

### 方式 A：填充 god 子頁（gods/）

先找到來源，再把空殼或可疑的神祇頁改寫爲神話條目；只寫來源支持的內容，不憑模型記憶補情節。結構：

```
# 宙斯 (Zeus)

- **文化：** 希臘神話 (Greek Mythology)
- **職掌：** 眾神之王、天空、雷電、秩序與正義

## 概述
[神祇的出生、親屬關係、在萬神殿中的地位]

## 神話事蹟
[2-3個最重要的神話故事，包含具體情節與細節]

## 跨文化對應
[列出其他文明中功能對應的神祇，附簡短分析]

## 相關神祇
[父母、配偶、子女、盟友與宿敵]

## 出現在
[在哪些文獻/史詩中出現]
```

### 方式 B：填充 story 子頁（stories/）

```markdown
# 故事標題 (Title)

- **文化：** [所屬文化]

## 故事背景
[故事的起因、人物、文化脈絡]

## 情節
[詳述故事發展，可分段落/階段]

## 跨文化平行
[在其他文明中是否有類似故事]

## 相關主題
[標籤式關聯到 themes/ 中的主題]
```

### 方式 C：撰寫分析文章（analyses/，發想層）

分析文章是 AI 彙整發想，不考核來源。開頭放 frontmatter（`type: analysis`、`layer: synthesis`），H1 下方放提示行。應包含：

- **跨文化比較表**（表格呈現不同文明的異同）
- **具體神話情節**（寫出人物與事件，不要泛泛之談）
- **象徵／結構分析**（神話背後的文化意義）
- **延伸閱讀**（可省略；要列就用「延伸閱讀（AI 列出，未查證）」標題）
- **篇幅**：中文 2,000 字以上（目標 3,000）

### 方式 D：網路搜尋輔助

對於需要最新學術資料、特定神話細節或考古發現的條目：
1. 使用網路搜尋功能查詢相關資料
2. 只把開到內文的來源所支持的內容寫進條目
3. 在條目中標註參考來源

## 文化資料庫現狀

各類頁數見 `README.md` 的「當前狀態」與 `stats/index.md`，由 `python3 scripts/generate_stats.py` 產生，不要在本檔手寫數字。

## 資料來源追溯—引用規範（資料層）

資料層條目（文化總覽、神祇、故事、主題）**必須**包含原始文獻或學術著作引用，詳見 `references/citation-standard.md`。發想層不受本節約束。

### 書目必須查證後才能寫

2026-12 曾有一個月的自動產出含大量編造書目（作者真、書名假），CI 只檢查格式，全部放行。因此：

- 每一筆書目都要先上網查到，確認作者、書名、出版社、年份一致，而且那本書確實支持本頁內容；查不到就不要寫。
- 外文著作寫原文書名（例：Eck, Diana L. *Banaras: City of Light*. Alfred A. Knopf, 1982.），不要自創中譯書名。
- 原始文獻寫到卷／章／節。
- 某個文化沒有相關材料時就不要列入，不要用同一句話套在每個文化上。
- 開新題前先查 `analysis-index.md`；同一母題已有文章時，深化舊文章，不要另開一篇（發想層也一樣）。

### CI 檢查（`python3 scripts/ci_checks.py`）

- 標題層級、站內連結、孤兒檔案、索引是否過期。
- 每頁的 frontmatter、H1、檔名；發想層的提示行與書目標題；資料層書目區塊不可連到 `analyses/` 或 `comparisons/`。
- 資料層的參考文獻區塊（`gods/`、`stories/`、`themes/`）。
- 內容品質（`scripts/quality_checks.py`）：

| 類別 | 層 | 正文中文字數下限 | 文獻筆數下限 |
|---|---|---|---|
| `analyses/` | 發想 | 2,000（目標 3,000 以上） | 無 |
| `cultures/*/comparisons/` | 發想 | 600 | 無 |
| `themes/` | 資料 | 800 | 3 |
| `gods/`、`stories/` | 資料 | 600 | 2 |

  另外檢查譯名夾雜外文字元、分析文章彼此雷同、檔名只差大小寫（兩層都查）；外文書缺原文書名只查資料層。
- 既有缺口記在 `scripts/citation_baseline.txt` 與 `scripts/quality_baseline.txt`，只能減少。新頁面不合格就修正，不可加進基準線或調高上限。
- CI 通過不代表書目是真的，查證仍是作者的責任。

## 新增文化條目標準

```json
{
  "id": "culture-id",
  "name": "中文名稱",
  "name_en": "English Name",
  "region": "地理區域",
  "era": "歷史時期",
  "sources": ["原始文獻1", "原始文獻2"],
  "motifs": ["母題1", "母題2"],
  "parallels": [["本地概念", "跨文化對應"]],
  "creation": "創世神話段落...",
  "flood": "洪水傳說段落...",
  "pantheon": "神系列表...",
  "stories": ["故事1", "故事2"],
  "order": <number>
}
```

## 新增主題標準

主題頁 `themes/<id>.md` 手寫維護，`regenerate_all.py` 只由 catalog 產生 `themes/00-index.md`。新增主題時兩邊都要加。

```json
{
  "id": "theme-id",
  "name": "中文名稱",
  "name_en": "English Name",
  "cultures_covered": ["Culture1", "Culture2"],
  "key_observations": "關鍵觀察段落...",
  "order": <number>
}
```
