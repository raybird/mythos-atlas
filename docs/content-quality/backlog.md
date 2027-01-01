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

## 2027-01-01 可疑子頁查證結果

上一節清單與原有 5 頁共 129 頁已處理：改寫 89、撤下 40，理由與書目狀態記在 `ledger.json`（batch `AA-suspect-2027-01-01`）。上面兩節的清單因此作廢。有些書目只確認存在或經摘要、維基轉述，逐頁限度見 `ledger.json` 的 `refs`、`unsure`。

查證時又看到、尚未查證的頁面（路徑省略 `cultures/`）：

- aboriginal：comparisons/trickster-figures、gods/Yhi-Sun-Goddess
- ainu：gods/Kunnecup-kamuy
- armenian：comparisons/tir-nabu-thoth-writing-gods
- basque：stories/amalur-creation
- caucasian：gods/Setenaya（與 Satana-Nart-Wisdom 重複）、stories/{batradz-eternal-battle,batradz-steel-body}、comparisons/sole-weakness-global
- dacian：gods/Kandaon；analyses/inca-creation-flood-comparative（路徑在 analyses/）
- hittite：stories/kumarbi-cycle
- inuit：comparisons/Akna與全球生育女神跨文化比較（依據的 Akna 頁已撤下）；index.md 仍把衣物造獸歸給 A'akuluujjusi，查無學術依據
- maori：gods/Pakea（沿用已撤下的 Matawhero 故事）
- mapuche：stories/lituche-first-man
- nubian：comparisons/nile-flood-comparison、stories/sacred-mountain-jebel-barkal
- phoenician：stories/艾什穆恩與阿斯托諾厄
- polynesian：stories/tinirau-whale
- sami：stories/{saivu-paradise,Juoksáhkká神話與男孩命定}
- tupi-guarani：comparisons/origin-of-death-myths、gods/Abaangui
- vietnamese：gods/{than-tru-troi,Long-Do-Bach-Ma}

## 2027-01-01 第二批可疑子頁查證結果

上一節的 17 個資料頁已處理：改寫 9、撤下 8，紀錄在 `ledger.json`（batch `AB-suspect-2027-01-01`）。上一節的比較頁與分析文章屬發想層，不考核來源。

查證時又看到、尚未查證的資料頁，已標 `suspect`（路徑省略 `cultures/`）：

- basque：stories/{eguzki-ilargi-birth,eguzkilore-legend}（情節與書目可疑）
- caucasian：stories/kurdalagon-forge-batradz-blade（「鍛刀」傳說與書目可疑）
- hittite：stories/song-of-emergence（寫成末世論讚歌，與 CTH 344 的神王更替不符）、stories/ship-of-silver（冥界航行情節可疑）
- maori：gods/Tanioro（查無此神的跡象，名字拆解與事蹟可疑）
- mapuche：gods/Lituche（與已查證的 stories/lituche-first-man 矛盾）

## 2027-01-01 初篩

未查證的 1,859 個神祇與故事頁已初篩，分級、疑似重複與放錯目錄的頁面見 [triage.md](triage.md)。

## 2027-01-01 約魯巴可疑頁查證結果

約魯巴的 49 個可疑頁、放錯在蘇美目錄的 `timi-of-ede.md`、2 個與可疑頁重複的頁面，加上 16 個要接替撤下頁的神祇頁，共 68 頁已處理：改寫 38、撤下 30，紀錄在 `ledger.json`（batch `AC-yoruba-2027-01-01`）。Verger、Prandi、Abimbola 等原書多半沒讀到，逐頁限度見 `unsure`。

查證時又看到、尚未查證的資料頁，已標 `suspect`（路徑省略 `cultures/yoruba/`）：

- gods/{iroko,orisha-oko}（情節與改寫後的同名故事頁不合）
- stories/eshu-two-friends（人名與擴寫可疑；較早的記錄是 Baudin 1884）、stories/moremi-legend（與 Johnson 的記載相反）、stories/oya-tornado-goddess（多處情節無出處）

還沒補進頁面：巴西的 Exu 在 Oxalá 家十六年而掌管十字路口的故事，只見搜尋摘要，要核對 Prandi《Mitologia dos Orixás》原書。

## 2027-01-01 馬雅可疑頁查證結果

馬雅的 41 個可疑頁、15 個重複或要接替撤下頁的頁面已處理，另在 3 個查證過的頁面補入撤下頁留下的材料，共 59 頁：改寫或補入 38、撤下 21，紀錄在 `ledger.json`（batch `AD-mayan-2027-01-01`；補入的 3 頁併在原紀錄）。逐頁限度見 `unsure`。

查證時又看到、尚未查證的資料頁，已標 `suspect`（路徑省略 `cultures/mayan/`）：

- gods/Bolon-Yokte-Ku（書目與說法可疑）、gods/渾渾阿普（與已查證的 gods/hun-hunahpu 同一人物）
- stories/hero-twins-ballgame-xibalba（球內灌鉛、三天後復活等與原典不合，且與 stories/hero-twins-xibalba 重複）、stories/the-thirteen-baktun（把阿茲特克的五太陽當成馬雅紀元，有沒註明出處的長引文）

待補主題：猶加敦守護天然井的大蛇 Tsukán，可查 Evia Cervantes 2007（只確認書目）。發想層 comparisons/maize-deities 通篇把 Yum Kaax 當玉米神，comparisons/black-deities-sacred-darkness-cross-cultural 仍把 Xaman Ek 當北極星神，改寫時一併修正。

## 2027-01-01 波斯可疑頁查證結果

波斯的 31 個可疑頁與 11 個重複或可能保留的頁面，共 42 頁已處理：改寫 36、撤下 6，紀錄在 `ledger.json`（batch `AE-persian-2027-01-01`）。《王書》《功績》《亞斯納》《亞什特》《班達希申》《丹卡德》都對過舊英譯全文；《伊朗百科全書》網站擋自動讀取，相關說法多只讀到搜尋摘要，逐頁限度見 `unsure`。

查證時又看到、尚未查證的資料頁，已標 `suspect`（路徑省略 `cultures/persian/`）：

- stories/bahram-gur-haft-paykar（稱《王書》寫巴赫拉姆墜坑而死，《王書》裡他在睡夢中過世；又稱他滅馬茲達克教團，年代不合）
- stories/Yima-Vara（「七環金杯」、風暴中被鋸成兩半，與 gods/jamshid 矛盾；另與 stories/yima-golden-age 重複）
- stories/frashokereti-final-renovation（湖水沸騰成熔金屬河等情節可疑）

還沒統一的譯名：資料層其他波斯頁仍有「羅斯坦」「羅斯坦姆」「羅斯塔姆」（魯斯塔姆）、「斯拉奧沙」（斯勞沙），查到那些頁時一併改。

## 2027-01-01 印加可疑頁查證結果

印加的 20 個可疑頁、5 個可能承接內容的頁面，加上與改寫後內容矛盾的 gods/Kon，共 26 頁已處理：改寫 19、撤下 7；另在 2 個查證過的頁面（gods/Pachamama、gods/Supay）補入材料。紀錄在 `ledger.json`（batch `AF-incan-2027-01-01`；補入的 2 頁併在原紀錄）。逐頁限度見 `unsure`。

- gods/Urcaguary 原判撤下，審查者查到約 1560 年瓦馬丘科報告裡的 Uscaiguai，改為重寫；stories/yaravi-cradle-song 同樣由撤改留，寫加西拉索記的持罐公主。
- gods/阿馬魯（未查證）引加西拉索、瓦曼·波馬與 Arguedas 的說法還沒核對。stories/Ayar-siblings 與 stories/Ayar兄弟的考驗 重複，查 B 級頁面時合併。
- 檔名與內容不完全相符、暫不改名：stories/pachamama-coropuna（內容是科羅普納雪峰）、stories/IntiRaymi的起源（內容是祭典）、stories/yaravi-cradle-song（內容是哈拉威與持罐公主）。
