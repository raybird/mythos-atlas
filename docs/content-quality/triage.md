# 資料層初篩結果

日期：2027-01-01。對象是當時全部 `unverified` 的 1,859 個神祇與故事頁。逐頁判定在 [triage.json](triage.json)，欄位是 `file`、`grade`、`conf`（1–3，把握程度）、`points`（可疑之處）、`dup`（疑似重複的頁面）。

**初篩只憑模型的知識判讀，沒有上網，不是查證。** `points` 是查證時的線索，不可直接照著改頁面，也不可寫進 `ledger.json`。

## 分級

| 級 | 意思 | 頁數 | 頁面狀態 |
|---|---|---|---|
| A | 核心可疑：主角或主要情節很可能不存在，或與已知原典矛盾 | 432 | 改標 `suspect` |
| B | 細節可疑：主題真實，夾帶看似編造的情節、引文、儀式或書目 | 1,035 | 維持 `unverified` |
| C | 看來正常 | 385 | 維持 `unverified` |
| U | 題材太冷門，無法判斷 | 7 | 維持 `unverified` |

過去查證過的 678 個神祇與故事頁全部都有改動，所以 C 只代表排在後面查，不代表沒有錯。

## 準確度

- 判讀前，用 40 頁已有查證結果的舊版頁面盲測（Sonnet）：核心編造的 21 頁全部判 A；主題真實的 19 頁有 2 頁判 A、10 頁判 B、7 頁判 C。這 21 頁是情節最離譜的一批，較隱微的編造漏抓的機會較高。
- 判讀後，抽 64 頁由 Claude Opus 5.6 盲測複判：A 24 頁同意 16、降為 B 7、無法判斷 1；B 16 頁同意 14、改為 C 2；C 24 頁全部同意。兩次判讀都沒有上網，同意不等於正確。

## 各文化

「重複」是疑似重複的組數，含已查證的頁面。查證順序照 A 的頁數排；同一組重複頁要一起查，先確認留下的頁面含有另一頁查得到依據的內容，再撤頁。

| 文化 | A | B | C | U | 重複 |
|---|---|---|---|---|---|
| `yoruba` | 49 | 50 | 9 | 2 | 5 |
| `mayan` | 41 | 55 | 10 | 0 | 12 |
| `persian` | 31 | 78 | 11 | 0 | 8 |
| `incan` | 20 | 24 | 2 | 0 | 1 |
| `inuit` | 16 | 13 | 4 | 1 | 3 |
| `ainu` | 15 | 10 | 7 | 0 | 0 |
| `sumerian` | 14 | 94 | 30 | 0 | 7 |
| `aboriginal` | 14 | 22 | 9 | 1 | 0 |
| `nubian` | 14 | 16 | 5 | 0 | 1 |
| `mapuche` | 14 | 10 | 5 | 0 | 1 |
| `dacian` | 13 | 24 | 2 | 0 | 4 |
| `indigenous-americas` | 12 | 26 | 8 | 0 | 0 |
| `finno-ugric` | 11 | 27 | 3 | 0 | 2 |
| `baltic` | 11 | 26 | 12 | 0 | 3 |
| `scythian` | 11 | 19 | 9 | 0 | 2 |
| `hittite` | 10 | 26 | 9 | 0 | 1 |
| `sami` | 10 | 16 | 4 | 0 | 2 |
| `korean` | 10 | 13 | 6 | 0 | 1 |
| `slavic` | 9 | 26 | 6 | 0 | 7 |
| `vietnamese` | 9 | 25 | 7 | 0 | 3 |
| `basque` | 9 | 11 | 10 | 0 | 1 |
| `japanese` | 8 | 18 | 13 | 0 | 5 |
| `mongolian` | 8 | 11 | 7 | 0 | 1 |
| `etruscan` | 7 | 28 | 1 | 0 | 1 |
| `philippine` | 7 | 19 | 8 | 1 | 1 |
| `phoenician` | 7 | 10 | 6 | 0 | 0 |
| `tibetan` | 6 | 21 | 10 | 0 | 1 |
| `caucasian` | 6 | 11 | 7 | 0 | 1 |
| `tupi-guarani` | 5 | 19 | 3 | 0 | 1 |
| `armenian` | 5 | 8 | 6 | 1 | 0 |
| `mesopotamian` | 4 | 29 | 10 | 0 | 1 |
| `african` | 4 | 13 | 9 | 0 | 0 |
| `pre-islamic-arabian` | 4 | 12 | 4 | 0 | 0 |
| `siberian` | 4 | 12 | 7 | 1 | 0 |
| `greek` | 4 | 11 | 18 | 0 | 2 |
| `minoan` | 3 | 23 | 16 | 0 | 2 |
| `polynesian` | 2 | 36 | 8 | 0 | 1 |
| `egyptian` | 2 | 14 | 10 | 0 | 0 |
| `roman` | 1 | 22 | 16 | 0 | 0 |
| `norse` | 1 | 18 | 14 | 0 | 1 |
| `maori` | 1 | 17 | 12 | 0 | 2 |
| `hindu` | 0 | 32 | 6 | 0 | 1 |
| `celtic` | 0 | 26 | 8 | 0 | 0 |
| `chinese` | 0 | 14 | 18 | 0 | 0 |
| 合計 | 432 | 1,035 | 385 | 7 | 85 |

## 疑似重複

共 85 組、180 頁（路徑省略 `cultures/`）。神祇頁與故事頁講同一段完整情節時也列入，是否合併在查證時決定。

- baltic：gods/Jumis、stories/朱米斯之獵
- baltic：stories/Saulės dukterys（太陽的女兒們）、stories/saules-meita-sun-daughters
- baltic：stories/Saulės-vestuvės、stories/Saulė的婚禮
- basque：gods/JaunZuria、stories/scottish-princess-sea-serpent
- caucasian：stories/sosruko-death、stories/sosruko-wheel-balsag
- dacian：gods/Bendis、gods/Diana_Bendis
- dacian：gods/Manole、stories/Meșterul Manole工匠獻祭
- dacian：stories/Decebalus最後之戰、stories/德凱巴魯斯的犧牲
- dacian：stories/dochia-transformation、stories/巴貝勒的傳說
- etruscan：stories/Tages犁溝神啟、stories/the-lymphoma-oracle
- finno-ugric：stories/Sampo的鍛造與爭奪、stories/波赫尤拉的遠征
- finno-ugric：stories/Väinämöinen的琴聲與萬物、stories/kantele-pike-origin
- greek：stories/帕里斯的審判、stories/帕里斯的審判與特洛伊木馬
- greek：stories/潘朵拉之盒、stories/潘朵拉的創作與盒子
- hindu：stories/羅摩與悉多、stories/羅摩衍那歷險
- hittite：stories/storm-gods-awakening、stories/telipinu-disappearance
- incan：stories/Ayar-siblings、stories/Ayar兄弟的考驗
- inuit：gods/Aningan-Malina、stories/aningan-malina-sun-moon
- inuit：stories/Sedna完整起源、stories/nuliajuk-underworld-revenge
- inuit：stories/sedna-and-the-shaman、stories/sedna-shamanic-descent
- japanese：gods/Omoikane、gods/八意思兼神
- japanese：stories/伊邪那岐命的禊與黃泉歸來、stories/伊邪那美命赴黃泉
- japanese：stories/國讓、stories/國讓神話
- japanese：stories/天孫降臨、stories/齒舞與五十鈴川——天孫降臨
- japanese：stories/天岩戶、stories/天照大神隱身、stories/天鈿女命之神樂
- korean：gods/자청비、stories/세경본풀이
- maori：gods/Matariki、stories/matariki-new-year-stars
- maori：stories/maui-steals-fire-full、stories/maui-steals-fire
- mapuche：gods/Güñelve、gods/Wünelfe
- mayan：gods/Chak-Ek、gods/Noh-Ek
- mayan：gods/Hero-Twins、gods/Hunahpu、gods/Xbalanque
- mayan：gods/Wacah-Chan、gods/Wakah-Chan
- mayan：gods/hun-hunahpu、gods/渾渾阿普
- mayan：gods/wayob-companion-spirits、gods/瓦約伯——瑪雅守護靈伴
- mayan：stories/defeat-of-xibalba-lords、stories/hero-twins-ballgame-xibalba、stories/hero-twins-xibalba
- mayan：stories/first-dawn-maize-people、stories/maize-people-creation
- mayan：stories/hun-hunahpu-xibalba、stories/七胡納胡普的隕落
- mayan：stories/maize-god-beheading、stories/maize-god-resurrection、stories/maize-god-xibalba
- mayan：stories/origin-maya-ballgame、stories/sacred-ballgame-origin
- mayan：stories/popol-vuh-creation、stories/創世之初
- mayan：stories/sun-moon-creation、stories/英雄雙子化日月
- mesopotamian：stories/埃努瑪·埃利什創世、stories/馬爾杜克戰提亞瑪特
- minoan：stories/birth-of-zeus-crete、stories/birth-of-zeus、stories/kouretes-zeus-birth-cave
- minoan：stories/daedalus-and-icarus、stories/daedalus-labyrinth
- mongolian：gods/Gazar-Eej、gods/Itugen
- norse：stories/thrymskvida、stories/索爾的婚禮
- nubian：stories/amanirenas-roman-treaty、stories/candace-queen-meroe
- persian：gods/Aka-Manah、gods/Akoman
- persian：stories/Keresaspa-dragon、stories/garshasp-dragon-slayer
- persian：stories/Yima-Vara、stories/yima-golden-age
- persian：stories/Zarathustra-revelation、stories/zarathustra-birth
- persian：stories/ardashir-divine-origin、stories/ardashir-sassanian-rise
- persian：stories/rostam-sohrab-tragedy、stories/rostam-sohrab
- persian：stories/simurgh-covenant、stories/simurgh-king-sinuhe
- persian：stories/zahhak-serpent-king、stories/卡韋鐵匠起義、stories/費里敦與佐哈克的傳說
- philippine：gods/Mayari、stories/mayari-apolaki-battle、stories/sun-moon-brightness
- polynesian：stories/maui-slows-sun-expanded、stories/maui-slows-sun
- sami：gods/Beaivi、gods/Biejvvene
- sami：stories/beaivi-return、stories/薩米冬至祭儀與太陽回歸
- scythian：stories/Scyles王的悲劇、stories/scyles-and-the-bacchic-initiation
- scythian：stories/amazon-origin-sauromatae、stories/scythian-amazons-sauromatae、stories/薩烏洛馬泰人起源
- slavic：gods/Marzanna、gods/Morana
- slavic：gods/Radegast、gods/斯瓦羅日奇
- slavic：gods/Svetovid、gods/Svyatovit
- slavic：gods/Zorya、gods/佐莉亞
- slavic：stories/ivan-grey-wolf、stories/火鳥的羽毛
- slavic：stories/jarilo-marzanna-cycle、stories/morana-jarilo-cycle
- slavic：stories/sadko-underworld、stories/漁夫薩姆
- sumerian：gods/Belili、gods/Geshtinanna
- sumerian：gods/Nidaba、gods/Nisaba
- sumerian：gods/Nininsina、gods/Ninisina
- sumerian：stories/debate-ewe-and-wheat、stories/lahar-ashnan-debate
- sumerian：stories/emesh-enten-debate、stories/sumerian-debate-winter-summer
- sumerian：stories/inanna-courtship、stories/inanna-sacred-marriage
- sumerian：stories/nungal-prison-origin、stories/nungal-prison
- tibetan：gods/Shenrab-Miwo、gods/shenrab-miwo-detailed
- tupi-guarani：gods/Tau-Kerana、stories/tau-and-kerana-seven-monsters
- vietnamese：stories/cay-neu-legend、stories/su-tich-cay-neu
- vietnamese：stories/chu-dong-tu-tien-dung、stories/chuy-dong-tu-gap-tien
- vietnamese：stories/ho-guom-le-loi、stories/su-tich-ho-guom
- yoruba：gods/Oshumare、gods/oshunmare
- yoruba：gods/erinle、gods/inle
- yoruba：gods/iyami-agba、gods/iyami-aje
- yoruba：stories/eshu-dual-color-hat、stories/eshu-mischief、stories/eshu-two-friends
- yoruba：stories/ogun-iron-journey、stories/ogun-opens-path、stories/ogun-seven-year-road

## 放錯目錄

- sumerian/stories/timi-of-ede.md：內容是約魯巴的 Timi of Ede 故事。（2027-01-01 已搬到 `yoruba/stories/`）
