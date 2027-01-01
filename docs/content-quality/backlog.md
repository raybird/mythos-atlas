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

## 2027-01-01 總覽頁查證時發現的可疑子頁（未覆核、未修改）

查證 44 個 `cultures/*/index.md` 時順帶看到，多數只讀了開頭。路徑省略 `cultures/<文化>/` 與 `.md`。44 個總覽頁本身都只算部分查證：主要敘述查過，神系、母題、故事清單多半只比對子頁。

- aboriginal：stories/wati-kutjara-lizard-men、gods/Bamapana-Trickster、stories/yhi-creates-life
- african：comparisons/非洲洪水神話比較
- ainu：stories/ainu-flood-legend、stories/fox-wedding、gods/Ae-oyna-kamuy
- armenian：gods/tir、gods/Aralez
- basque：stories/basque-flood-myth、comparisons/flood-myths-basque-global、gods/{Urtzi,Ilargi,Amalur,Sugaar}
- caucasian：gods/{Washtin,Dyela,Satana-Nart-Wisdom}、stories/{nart-great-flood,nart-origin-creation,batradz-death,soslan-chalice-death}
- celtic：comparisons/大洪水(神族戰爭淹沒)
- dacian：gods/{Zalmoxis,Gebeleizis,Pleistoros,Dacian_Mars,Kotys}（疑似有假引文）、stories/{達基亞人的泥土起源,白鶴引路,Gebeleizis懲罰不義,Zalmoxis地下居所三千年}
- etruscan：stories/{etruscan-creation,etruscan-ages-of-the-world}、gods/{Selvans,Culsans}
- finno-ugric：stories/Kullervo的復仇與命運、comparisons/flood-myths-cross-cultural
- greek：gods/阿瑞斯、stories/阿多尼斯與戰神的年度戰爭
- hittite：stories/kingship-in-heaven、gods/Hepat
- incan：gods/{Supay,Viracocha}、stories/Viracocha-wanderings、comparisons/安地斯洪水神話比較
- inuit：stories/{aakuluujjusi-garment-creation,北極大洪水}、gods/{Nerrivik,Pinga,Akna,Tekkeitsertok,Anguta}
- korean：gods/{마고할미,관음보살}、comparisons/韓國洪水神話跨文化比較
- maori：gods/{Tū-matauenga,Whiro,Rehua,Uenuku,Haumia-tiketike,Hine-ahu-one}、stories/{tane-retrieves-knowledge,matawhero-tinirau-whale,Hatupatu與鳥女}、comparisons/flood-myths-global
- mapuche：stories/{創世神話,Admapu法則的起源}、gods/{Wangulen,Elche}
- minoan：comparisons/thera-eruption-myth、stories/the-priestess-of-the-winds
- mongolian：comparisons/{蒙古洪水神話跨文化比較,蒙古創世神話跨文化比較}
- nubian：gods/{Amun-of-Napata,Upuat,Makedeke,Sebiumeker-Dedun,Anhur,Mandulis}、stories/{candace-alexander,jebel-barkal-origin}、comparisons/nubian-flood-global-comparison
- philippine：comparisons/philippine-flood-comparison、stories/{philippine-flood-bathala,philippine-creation}
- pre-islamic-arabian：gods/{Sayin,Amur,Talab,Yauq,Ruda}、stories/祖·哈拉薩聖所的毀滅
- sami：stories/{earth-diver-creation,reindeer-origin,northern-lights-origin,joik-origin,maattarahkka-three-daughters}、gods/{Leaibolmmai,Rana-Nieida,saivu}
- siberian：comparisons/北亞洪水神話跨文化比較
- slavic：gods/{Chernobog,Belobog,Triglav}、stories/斯拉夫創世與神鴨
- sumerian：stories/{ziusudra-flood-narrative,enki-ninmah-creation}
- tibetan：stories/{manasarovar-flood-rebirth,heaven-earth-separation-bon,赤傑曲巴創世}、gods/Chi-Je-Chu-Pa、comparisons/creation-myths-comparison
- tupi-guarani：stories/{mair-steals-fire,yvy-maraey,paje-shaman-ascent-medicine,yara-fisherman,origem-da-morte,abaangui-moon}、gods/{Monan,Pajé,Tupajara,Ruda}
- vietnamese：comparisons/ascending-animal-toponyms、stories/{thang-long-1010,trum-troi-creation}
