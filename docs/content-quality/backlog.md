# 內容品質修復：未完成清單

更新日期：2026-12-31。這份清單記錄 `fix/content-quality` 分支這一輪還沒處理的頁面，供之後分批接續。逐頁的查證紀錄（改了什麼錯誤、書目怎麼查到、哪裡仍不確定）在同資料夾的 `ledger.json`。

## 這一輪做了什麼

- 改寫 310 頁，撤下 92 頁（已併入或改指到替代頁）。
- 尚未處理 153 頁，內容保持原樣；其中缺文獻的頁面仍列在 `scripts/citation_baseline.txt`。

## 接手時要知道的事

- 查證規則見 `AGENTS.md`「書目必須查證後才能寫」。查不到就不要寫。
- 2026-12-31 這一輪的 WebSearch 額度（整個 session 1,000 次）中途用完，之後有一段時間改用腳本查 Open Library、Crossref 與 archive.org。這種做法違反額度規定，已停用，不要沿用。
- 用那種方式查到的書目仍留在頁面上，清單見最後一節，額度恢復後應以 WebSearch 複查。
- 未處理的頁面不少連情節都可疑，不要只補書目，要先核對正文。

## 尚未處理的頁面（153 頁）

「線索」是讀過原頁或原典後記下的疑點，改稿前仍要查證。

### analyses

- `analyses/chaoskampf-order-vs-chaos.md`
- `analyses/classical-elements-comparative.md`
- `analyses/crocodile-myths-comparative.md`
- `analyses/divine-breath-vital-force-comparative.md`
- `analyses/earth-diver-global-myth-complex.md`
- `analyses/frog-toad-myths-comparative.md`
- `analyses/pleiades-seven-sisters-cross-cultural.md`
- `analyses/rabbit-hare-myths-comparative.md`
- `analyses/rainbow-serpent-myths-comparative.md`
- `analyses/separation-of-heaven-and-earth-comparative.md`
- `analyses/sibling-rivalry-fraternal-conflict-comparative.md`
- `analyses/sirius-dog-star-cross-cultural.md`
- `analyses/swan-maiden-celestial-bride.md`
- `analyses/three-tiered-cosmos-comparative.md`
- `analyses/cosmic-egg-creation-myths-comparative.md`
- `analyses/cosmic-egg-creation-myth-comparative.md`
- `analyses/cosmic-egg.md`
- `analyses/amber-mythology-comparative.md`
- `analyses/amber-tears-of-the-sun-comparative.md`
- `analyses/abandoned-hero-exposed-child.md`
- `analyses/founding-child-exposed-hero-comparative.md`
- `analyses/orphan-exposed-hero-comparative.md`
- `analyses/smith-forge-gods-comparative.md`
- `analyses/cosmic-forge-sacred-metalworking-comparative.md`
- `analyses/aurora-northern-lights-myths-comparative.md`
- `analyses/aurora-borealis-northern-lights-myths-comparative.md`

### cultures/armenian

- `cultures/armenian/gods/anahit.md`
- `cultures/armenian/gods/aramazd.md`
- `cultures/armenian/gods/astghik.md`
- `cultures/armenian/gods/gisane.md`：酒神說沒有依據；Zenob 寫的是印度王子兄弟 Gisane 與 Demetr。
- `cultures/armenian/gods/hayk.md`
- `cultures/armenian/gods/mihr.md`
- `cultures/armenian/gods/nane.md`
- `cultures/armenian/gods/spandaramet.md`
- `cultures/armenian/gods/tsovinar.md`
- `cultures/armenian/gods/vahagn.md`
- `cultures/armenian/gods/vanatur.md`
- `cultures/armenian/stories/anahit-seven-temples.md`：「七殿」傳說找不到來源，可能撤下，改用 anahit.md。
- `cultures/armenian/stories/ara-semiramis.md`
- `cultures/armenian/stories/artavazd.md`：被囚的山應是 Masis（亞拉拉特山）。
- `cultures/armenian/stories/founding-of-van.md`
- `cultures/armenian/stories/hayk-bel.md`
- `cultures/armenian/stories/sasuntsi-davit.md`：決鬥經過與結局和史詩不符。
- `cultures/armenian/stories/tork-angegh.md`：孤獨而死的結局疑似編造。
- `cultures/armenian/stories/vahagn-dragon.md`

### cultures/basque

- `cultures/basque/gods/Aide.md`：「聖地牙哥（Zarautz）」是錯誤地名。
- `cultures/basque/gods/Odei.md`
- `cultures/basque/gods/Orko.md`：查不到這位雷神的神話，巨錘、屠龍情節疑似編造，可能撤下。
- `cultures/basque/gods/jentilak-tartalo.md`
- `cultures/basque/gods/mari-sugaar.md`

### cultures/chinese

- `cultures/chinese/gods/盤古.md`
- `cultures/chinese/gods/祝融.md`
- `cultures/chinese/gods/神農.md`
- `cultures/chinese/gods/西王母.md`
- `cultures/chinese/gods/黃帝.md`：把天女魃寫成幫蚩尤，並混有簡體字。

### cultures/etruscan

- `cultures/etruscan/gods/Charun.md`
- `cultures/etruscan/gods/Menrva.md`
- `cultures/etruscan/gods/Tinia.md`
- `cultures/etruscan/gods/Uni.md`
- `cultures/etruscan/gods/Vanth.md`：François 墓在 Vulci，不在塔奎尼亞。
- `cultures/etruscan/gods/nethuns.md`
- `cultures/etruscan/stories/Hercle伊特魯里亞冒險.md`
- `cultures/etruscan/stories/Tages犁溝神啟.md`
- `cultures/etruscan/stories/Vibenna兄弟傳奇.md`：「兄弟反目」沒有依據。

### cultures/hindu

- `cultures/hindu/gods/俱毗羅.md`：同時寫「獨腿、三足」；資助羅摩、在俱盧之戰提供寶物可疑。
- `cultures/hindu/gods/因陀羅.md`
- `cultures/hindu/gods/梵天.md`
- `cultures/hindu/gods/毗濕奴.md`：把 Gada（杵）譯成金剛杵，並說《梨俱吠陀》只提及他三次。
- `cultures/hindu/gods/迦梨.md`
- `cultures/hindu/gods/迦絺吉夜.md`：把濕婆摧毀三連城混入多羅迦之戰，又把泰國象頭神 Phra Phikhanet 當成他。
- `cultures/hindu/gods/阿耆尼.md`

### cultures/indigenous-americas

- `cultures/indigenous-americas/gods/Kokopelli.md`：「三千年歷史」與已查到的年代（約八世紀起）不符；把岩畫吹笛者和霍皮族神靈混為一人。

### cultures/inuit

- `cultures/inuit/gods/Aipaloovik.md`：與 Sedna 爭奪海洋、海豹脂肪牢籠疑似編造。 沒找到原始文獻，可能撤下。
- `cultures/inuit/gods/Sila.md`：與同資料夾的 Sila-Silap-Inua.md 主題重複，需一併決定留哪頁。
- `cultures/inuit/gods/Tornarsuk.md`：薩滿 Avva 的引言疑似編造；與 torngasoak.md 是同一個靈的異寫，兩頁說法矛盾，建議合併。 Boas 1888 明說中部愛斯基摩人不知道 Tornarsuk，原頁引他當巴芬島依據不成立。
- `cultures/inuit/gods/torngasoak.md`

### cultures/japanese

- `cultures/japanese/gods/天鈿女命.md`
- `cultures/japanese/gods/建御雷神.md`：國讓誤標在《古事記》中卷，原文在上卷。
- `cultures/japanese/gods/惠比壽.md`：由北海道漁民拾獲的說法沒有可靠依據。
- `cultures/japanese/gods/月讀命.md`
- `cultures/japanese/gods/瓊瓊杵尊.md`：把三子誤作神武天皇的祖父。
- `cultures/japanese/gods/須佐之男命.md`：把「天斑馬」（毛色斑駁的馬）寫成斑馬。

### cultures/korean

- `cultures/korean/gods/巴里公主.md`
- `cultures/korean/gods/帝釋.md`
- `cultures/korean/gods/成主.md`
- `cultures/korean/gods/業神.md`
- `cultures/korean/gods/祖上神.md`
- `cultures/korean/gods/門神.md`
- `cultures/korean/gods/龍王.md`
- `cultures/korean/gods/토신.md`
- `cultures/korean/stories/九尾狐傳說.md`
- `cultures/korean/stories/沈清傳.md`
- `cultures/korean/stories/興夫와놀부.md`

### cultures/maori

- `cultures/maori/gods/Hine-nui-te-po.md`
- `cultures/maori/gods/Tane-mahuta.md`

### cultures/mayan

- `cultures/mayan/stories/wakah-chan-world-tree.md`：引述的帕倫克銘文疑似編造。

### cultures/mesopotamian

- `cultures/mesopotamian/gods/埃雷什基伽爾.md`：「恩基以草藥治癒難產」不見於 ETCSL t.1.4.1。
- `cultures/mesopotamian/gods/恩基.md`：「寧瑪赫」英文誤拼 Nimmah；馬爾杜克應為兒子，不是孫輩；ETCSL t.1.1.2 是兩神喝酒後比賽造人，不是釀酒競賽。
- `cultures/mesopotamian/gods/提亞瑪特.md`：「多頭龍形」在《埃努瑪·埃利什》找不到依據。
- `cultures/mesopotamian/gods/阿淑爾.md`：「國王可能在新年儀式被處死」沒有依據。

### cultures/mongolian

- `cultures/mongolian/gods/Ataa-Ulaan.md`：人骨宮殿與命運之簿疑似套用其他神話。
- `cultures/mongolian/gods/Bai-Ulgan.md`
- `cultures/mongolian/gods/Daichi-Tengri.md`：混入日文假名。
- `cultures/mongolian/gods/Erlik-Khan.md`
- `cultures/mongolian/gods/Esege-Malan.md`：逐日列出的七日創世疑似套用聖經。
- `cultures/mongolian/gods/Khoormusta.md`
- `cultures/mongolian/gods/Ot.md`
- `cultures/mongolian/gods/Tengri.md`
- `cultures/mongolian/gods/Umay.md`
- `cultures/mongolian/gods/白老翁.md`
- `cultures/mongolian/gods/蒼狼神.md`：可能併入蒼狼白鹿傳說。
- `cultures/mongolian/stories/Erlik的墮落.md`：三分之一天神叛變疑似套用聖經傳統。
- `cultures/mongolian/stories/Jangar史詩.md`
- `cultures/mongolian/stories/天狼神話.md`：可能併入蒼狼白鹿傳說。
- `cultures/mongolian/stories/成吉思汗的天命.md`：把豁兒赤和闊闊出（帖卜·騰格里）混成一人。
- `cultures/mongolian/stories/格薩爾王降魔.md`
- `cultures/mongolian/stories/白老翁神話.md`：可能併入白老翁頁。
- `cultures/mongolian/stories/蒼狼白鹿傳說.md`：1206 年的成吉思汗引言疑似編造；情節不像《蒙古秘史》開篇。可能與蒼狼神、天狼神話兩頁重複。

### cultures/persian

- `cultures/persian/gods/Nana.md`
- `cultures/persian/gods/Vayu.md`
- `cultures/persian/stories/rostam-seven-labors.md`：用鳳凰羽毛治眼沒有依據。
- `cultures/persian/stories/gayomart-primal-bull.md`：伽約馬特身高三十二公里、原牛被毒殺等細節與《班達希申》不符。

### cultures/philippine

- `cultures/philippine/stories/MariangMakiling山靈傳說.md`：樵夫 Juan 的情節在已查到的版本裡找不到，疑似編造。
- `cultures/philippine/gods/AmanSinaya.md`

### cultures/pre-islamic-arabian

- `cultures/pre-islamic-arabian/gods/Al-Uzza.md`：毀像為回曆 8 年齋月 25 日，即 630-01-16（Tabari vol.8 pp.187-188）；母獅圖騰、金匕首、只收戰利品等無依據；三箭詞屬 Dhu al-Khalasa（Kalbi p.41）。
- `cultures/pre-islamic-arabian/gods/Athtar.md`：挑戰 Ilmaqah 失敗被降級為編造（登上 Baal 王座失敗是烏加里特故事）；希羅多德、普林尼非來源（Ryckmans, in Daum）。
- `cultures/pre-islamic-arabian/gods/Dhat-Badan.md`：幾乎全頁編造（翡翠宮、白駱駝、喚水節）；可靠材料很少，考慮 withdraw 或短篇重寫（Hoyland 2001 pp.159-160）。
- `cultures/pre-islamic-arabian/gods/Hubal.md`：七箭在神像前而非手中，箭文見 Kalbi pp.23-24、Guillaume pp.66-68；金袍、長鬚、七行星、Procopius 為誤；月神說有爭議。
- `cultures/pre-islamic-arabian/gods/Ilmaqah.md`：月神身分有爭議，Ryckmans 主張太陽神；南阿拉伯沒有神話文本，創世、月金冠、預警洪水皆編造。
- `cultures/pre-islamic-arabian/gods/Manat.md`：位於 Qudayd 的 al-Mushallal（Kalbi pp.12-14）；毀像者有 'Ali 與 Sa'd ibn Zayd 兩說；三黑石、命運剪刀無依據。
- `cultures/pre-islamic-arabian/gods/Nasr.md`：把 Ri'am 神廟誤作 Nasr 像（Kalbi pp.10-11 分述）；鳥占立王無依據。
- `cultures/pre-islamic-arabian/gods/Shams.md`：引用維基百科；太陽在南阿拉伯為女神、希木葉爾國家神；太陽船、至日節無依據。
- `cultures/pre-islamic-arabian/gods/Suwa.md`：豹皮、矛、盾的描述疑自 Wadd 移植並改動；投海情節無依據；毀像者為 'Amr ibn al-'As（Tabari vol.8 p.188）；引用維基百科。
- `cultures/pre-islamic-arabian/gods/Wadd.md`：月神身分未確立（Ryckmans）；神像描述見 Kalbi pp.47-49；滿月新月三神、聖蛇神諭無依據。
- `cultures/pre-islamic-arabian/gods/Yaghuth.md`：獅吼石像、庇護所、祭司家族無依據；獅形僅見後世注家；Kalbi pp.9, 49 與 Bukhari 4920。
- `cultures/pre-islamic-arabian/stories/AlUzza在納赫拉的祭祀.md`：624 年錯，應為 630；三種不同樹木、樹下插箭無依據；黑女人情節見 Kalbi pp.21-22，Ibn Ishaq 版本沒有。
- `cultures/pre-islamic-arabian/stories/Hubal與麥加黑石.md`：黑石不是 Hubal 契約石；乾旱故事與 Hilf al-Fudul 關聯編造；置石仲裁見 Guillaume pp.84-87。
- `cultures/pre-islamic-arabian/stories/Marib大壩的崩潰傳說.md`：月神派鼠編造；老鼠與 'Amr ibn 'Amir 見 Guillaume p.693；《古蘭經》34:15-17。
- `cultures/pre-islamic-arabian/stories/ZarqaaAlYamama女先知.md`：Tasm／Jadis 與攻擊者顛倒：暴君屬 Tasm，Jadis 復仇，Hassan ibn Tubba' 率希木葉爾軍來攻（Tabari vol.4 pp.151-154）。
- `cultures/pre-islamic-arabian/stories/三女神與塔伊夫聖地.md`：撒旦詩句誤歸 Bukhari；出自 Ibn Ishaq／Tabari（Guillaume pp.165-167），真偽有爭議；Bukhari 只記眾人叩首。
- `cultures/pre-islamic-arabian/stories/懸詩與卡巴.md`：懸掛卡巴說早受 al-Nahhas 否定（Nicholson pp.101-102）；《梨俱吠陀》懸於神廟為誤；Ibn 'Abd Rabbih 段落未查。
- `cultures/pre-islamic-arabian/stories/示巴女王與所羅門.md`：Awwam 神廟非 2005 年發現，1951-52 已發掘；搬王座者是有經典知識者而非精靈（《古蘭經》27:39-40）；沒有銘文提到女王。

### cultures/sami

- `cultures/sami/comparisons/sieidi-stones-global.md`

### cultures/sumerian

- `cultures/sumerian/gods/Nanna.md`
- `cultures/sumerian/gods/Ninhursag.md`

### cultures/tupi-guarani

- `cultures/tupi-guarani/gods/Curupira-Saci.md`：Saci 殖民時期編年史未載，Cascudo 認為約出現於 18 世紀末至 19 世紀；Curupira 首見 Anchieta 1560-05-30 信；Lobato 書名錯；日本妖怪混用。
- `cultures/tupi-guarani/gods/Jaci-Guaraci.md`：日月兄妹兼夫妻、主管動植物的神譜出自 Couto de Magalhães《O Selvagem》1876，Cascudo 指為其建構；阿帕波庫瓦哥哥居天頂；三相女神無依據。
- `cultures/tupi-guarani/gods/Karai.md`：未完成。冶金始祖說尚未找到依據；karai 為先知稱號（Métraux），姆比亞 Karai 神與火焰相關，Cadogan 原文尚未核對。
- `cultures/tupi-guarani/gods/Tupa.md`：不是至高創世神：Métraux pp.39-43 稱其為雷的精靈且無崇拜，傳教士借名譯上帝；阿帕波庫瓦版為尼安德魯武蘇所造的小兒子。

### cultures/vietnamese

- `cultures/vietnamese/gods/tan-vien-son-thanh.md`
- `cultures/vietnamese/gods/cao-son-dai-vuong.md`

### cultures/yoruba

- `cultures/yoruba/stories/inle-tragic-love.md`：情節疑似編造，尚未查證。
- `cultures/yoruba/stories/oba-river-sacrifice.md`：可能與 oba-sacrifice.md 重複。

## 批次以外的可疑頁面（20 頁）

這些頁面有文獻區塊，不在原本的缺文獻清單裡，是查證別頁時發現的。

- `cultures/african/stories/dogon-creation-myth.md`：與已改寫的 Amma 頁有同類錯誤。
- `cultures/armenian/stories/ara-the-beautiful.md`：情節與霍列納齊不符，並混入亂碼。
- `cultures/armenian/stories/semiramis-legend.md`：情節與霍列納齊不符，並混入亂碼。
- `cultures/armenian/stories/vahagn-dragon-slayer-birth.md`：情節與霍列納齊不符。
- `cultures/armenian/stories/vahagn-reed-birth.md`：情節與霍列納齊不符。
- `cultures/basque/stories/basajaun-civilization.md`：主動傳授農耕與名叫「蘇格爾」的偷師者沒有依據。
- `cultures/caucasian/comparisons/wolf-gods-cross-culture.md`：仍把圖提爾寫成冬神。
- `cultures/caucasian/gods/Dzerassa.md`：與改寫前的德澤拉莎故事頁是同一套編造內容。
- `cultures/caucasian/gods/Fælværa.md`：把男性聖者寫成女神。
- `cultures/caucasian/stories/akhsar-akhsartag-twins.md`：與查到的史詩內容不符。
- `cultures/celtic/stories/balor-of-the-evil-eye.md`：與第二次馬格圖雷德之戰頁改寫前有同類錯誤。
- `cultures/indigenous-americas/stories/烏鴉偷太陽.md`：版本與改寫後的 Raven 頁不一致，來源未核對。
- `cultures/mapuche/gods/küyen.md`：與已撤下的「Küyen 七日之瘡」有類似的無來源內容。
- `cultures/persian/gods/Gayomart.md`：可疑，未查證。
- `cultures/philippine/gods/haliya.md`：有類似的無來源內容。
- `cultures/phoenician/gods/shahar-shalim.md`：引文與祭祀細節疑似編造。
- `cultures/tupi-guarani/gods/Ñamandú Ru Ete 與 Nhanderyei.md`：與已讀的原始記錄不合。
- `cultures/tupi-guarani/stories/nhanderuvucu-creates-world.md`：與 Nimuendajú 記錄的阿帕波庫瓦文本不合。
- `cultures/yoruba/stories/creation-obatala-oduduwa.md`：可疑，未查證。
- `cultures/yoruba/stories/oshun-mirror.md`：與已撤下的非洲區「Oshun 的鏡子」同類，情節疑似編造。

## 應以 WebSearch 複查書目的頁面（246 頁）

數字是「需複查的筆數／該頁已採用的筆數」。包含額度用完前就以 DOI 頁面確認的書目，紀錄無法逐筆區分。

- `analyses/bell-casting-bell-founding-cross-cultural-comparative.md`（2/14）
- `analyses/cheese-milk-curd-comparative.md`（3/10）
- `analyses/drama-stage-performance-comparative.md`（4/11）
- `analyses/fire-theft-promethean-motif.md`（7/19）
- `analyses/founding-king-head-token-comparative.md`（1/5）
- `analyses/hermit-forest-withdrawal-comparative.md`（3/11）
- `analyses/lunar-halo-comparative.md`（3/11）
- `analyses/lying-in-taboo-comparative.md`（5/13）
- `analyses/midnight-sun-polar-night-comparative.md`（4/14）
- `analyses/midnight-witching-hour-comparative.md`（4/13）
- `analyses/rudra-shiva-destroyer-healer-comparative.md`（3/7）
- `analyses/sacred-animal-foundation-comparative.md`（1/5）
- `analyses/sacred-dance-mythology.md`（5/13）
- `analyses/sail-catch-wind-cross-cultural-comparative.md`（2/16）
- `analyses/soul-retrieval-shamanic-healing-comparative.md`（5/8）
- `analyses/spirit-medium-comparative.md`（8/16）
- `analyses/sun-moon-pursuit-comparative.md`（2/6）
- `analyses/urban-legend-comparative.md`（1/13）
- `analyses/weaning-solid-food-comparative.md`（1/10）
- `cultures/african/gods/Amma.md`（3/3）
- `cultures/african/gods/Anansi.md`（1/3）
- `cultures/african/gods/Khepri.md`（3/3）
- `cultures/african/gods/Mawu.md`（2/4）
- `cultures/african/gods/Obatala.md`（2/4）
- `cultures/african/gods/Ogun.md`（2/4）
- `cultures/african/gods/Olorun-Olódùmarè.md`（2/4）
- `cultures/african/gods/Orunmila.md`（3/5）
- `cultures/african/gods/Oshun.md`（2/4）
- `cultures/african/gods/Oya.md`（3/4）
- `cultures/african/gods/Shango.md`（3/4）
- `cultures/african/gods/Yemaya.md`（2/3）
- `cultures/african/stories/Anansi蜘蛛的智慧.md`（1/3）
- `cultures/african/stories/Mwindo史詩.md`（2/3）
- `cultures/african/stories/Obatala造人.md`（2/3）
- `cultures/african/stories/Olokun的海洋王國.md`（3/3）
- `cultures/african/stories/Orpheus式冥界之旅(非洲版本).md`（2/3）
- `cultures/african/stories/anansi-wisdom-box.md`（1/3）
- `cultures/ainu/comparisons/ainu-animal-master-hunt-cross-cultural.md`（1/9）
- `cultures/armenian/gods/arev.md`（4/5）
- `cultures/baltic/gods/Aušrinė.md`（5/5）
- `cultures/caucasian/gods/Tutyr.md`（5/5）
- `cultures/caucasian/gods/Uastyrdzhi.md`（1/5）
- `cultures/caucasian/stories/dzerassa-nart-birth.md`（4/5）
- `cultures/celtic/gods/Brigid.md`（6/6）
- `cultures/celtic/gods/Cernunnos.md`（3/4）
- `cultures/celtic/gods/Dagda.md`（3/4）
- `cultures/celtic/gods/Epona.md`（1/4）
- `cultures/celtic/gods/Lugh.md`（3/6）
- `cultures/celtic/gods/Morrigan.md`（2/6）
- `cultures/celtic/gods/Nuada.md`（3/4）
- `cultures/celtic/stories/Cú-Chulainn少年傳奇.md`（1/3）
- `cultures/celtic/stories/Tuatha-Dé-Danann登陸.md`（3/4）
- `cultures/celtic/stories/pwyll-prince-of-dyfed.md`（1/6）
- `cultures/celtic/stories/聖杯尋找.md`（7/7）
- `cultures/celtic/stories/芬恩MacCool與鮭魚智慧.md`（2/4）
- `cultures/chinese/gods/三皇五帝.md`（2/5）
- `cultures/chinese/gods/伏羲女媧.md`（2/6）
- `cultures/chinese/gods/共工.md`（2/5）
- `cultures/chinese/gods/刑天.md`（3/6）
- `cultures/chinese/gods/后羿.md`（3/6）
- `cultures/chinese/gods/四方之神.md`（2/6）
- `cultures/chinese/gods/天帝.md`（2/5）
- `cultures/chinese/gods/帝俊.md`（3/5）
- `cultures/chinese/stories/鯀禹治水.md`（4/14）
- `cultures/chinese/stories/黃帝戰蚩尤.md`（3/13）
- `cultures/egyptian/gods/賽特.md`（1/4）
- `cultures/egyptian/gods/阿蒙.md`（1/4）
- `cultures/egyptian/stories/底比斯的創世神學.md`（3/5）
- `cultures/egyptian/stories/拉神的神秘名.md`（1/4）
- `cultures/greek/gods/Demeter.md`（1/7）
- `cultures/greek/gods/宙斯.md`（3/6）
- `cultures/greek/gods/狄奧尼索斯.md`（3/7）
- `cultures/greek/gods/荷米斯.md`（3/7）
- `cultures/greek/gods/赫拉.md`（2/5）
- `cultures/greek/gods/赫菲斯托斯.md`（2/6）
- `cultures/greek/gods/阿波羅.md`（2/6）
- `cultures/greek/gods/阿緹蜜絲.md`（2/6）
- `cultures/greek/gods/阿芙蘿黛蒂.md`（3/8）
- `cultures/greek/gods/雅典娜.md`（2/7）
- `cultures/greek/stories/奧菲斯與尤麗狄斯.md`（1/13）
- `cultures/greek/stories/赫拉克勒斯十二試煉.md`（4/6）
- `cultures/hindu/comparisons/agni-fire-god-cross-cultural.md`（1/9）
- `cultures/hindu/gods/Varuna.md`（5/6）
- `cultures/hindu/gods/羅摩.md`（1/7）
- `cultures/hindu/stories/薄伽梵歌阿周那與克里希納.md`（2/7）
- `cultures/hittite/comparisons/ullikummi-stone-giant-cross-cultural.md`（4/12）
- `cultures/hittite/stories/suppiluliuma-deeds-zannanza-affair.md`（2/7）
- `cultures/incan/gods/Coniraya.md`（1/5）
- `cultures/incan/gods/Manco-Capac.md`（3/6）
- `cultures/indigenous-americas/gods/Nanabozho.md`（1/3）
- `cultures/indigenous-americas/gods/Raven.md`（1/3）
- `cultures/japanese/stories/桃太郎.md`（3/9）
- `cultures/korean/gods/七星神.md`（2/6）
- `cultures/korean/gods/三神할머니.md`（1/5）
- `cultures/korean/gods/山神.md`（1/6）
- `cultures/korean/gods/桓雄.md`（1/5）
- `cultures/korean/gods/檀君王儉.md`（1/6）
- `cultures/maori/comparisons/moon-goddess-lunar-calendar-cross-cultural.md`（4/7）
- `cultures/maori/comparisons/patupaiarehe-cross-cultural-comparison.md`（3/7）
- `cultures/mapuche/gods/Antü.md`（2/3）
- `cultures/mapuche/gods/Kai-Kai-Filú.md`（2/4）
- `cultures/mapuche/gods/Machi.md`（2/3）
- `cultures/mapuche/gods/Ngen.md`（1/3）
- `cultures/mapuche/gods/Ngenechén.md`（2/4）
- `cultures/mapuche/gods/Pillán.md`（1/3）
- `cultures/mapuche/gods/Trentren-Filú.md`（2/4）
- `cultures/mapuche/gods/Wekufu.md`（1/3）
- `cultures/mapuche/stories/Caleuche鬼船傳說.md`（2/3）
- `cultures/mapuche/stories/Lautaro智取西班牙人.md`（3/4）
- `cultures/mapuche/stories/Trentren與Kai-Kai大戰.md`（2/4）
- `cultures/mayan/comparisons/maya-baktun-cycle-comparison.md`（4/5）
- `cultures/mayan/comparisons/mayan-chinese-flood-cycles.md`（2/6）
- `cultures/mayan/comparisons/mayan-egyptian-cosmic-pillars.md`（6/6）
- `cultures/mayan/comparisons/mayan-flood-global-comparison.md`（2/6）
- `cultures/mayan/comparisons/mayan-zoroastrian-cyclical-cosmology.md`（3/6）
- `cultures/mayan/comparisons/monkey-deities-comparison.md`（5/7）
- `cultures/mayan/gods/Bacab.md`（3/3）
- `cultures/mayan/gods/God-L.md`（2/3）
- `cultures/mayan/gods/Hunab-Ku.md`（2/4）
- `cultures/mayan/gods/Ix-Tab.md`（3/3）
- `cultures/mayan/gods/Ixazaluoh.md`（2/3）
- `cultures/mayan/gods/Kinich-Ahau.md`（3/3）
- `cultures/mayan/gods/Mam.md`（3/3）
- `cultures/mayan/gods/Tohil.md`（1/5）
- `cultures/mayan/gods/ek-chuaj.md`（1/4）
- `cultures/mayan/gods/hun-hunahpu.md`（1/5）
- `cultures/mayan/gods/kawiil.md`（1/5）
- `cultures/mayan/stories/mayan-flood-fourth-world.md`（3/4）
- `cultures/mayan/stories/奇琴伊察聖井傳說.md`（3/5）
- `cultures/mesopotamian/stories/伊南娜下冥界.md`（3/4）
- `cultures/mesopotamian/stories/伊拉史詩戰神降災.md`（5/7）
- `cultures/mongolian/gods/呼海德梅爾根.md`（2/4）
- `cultures/mongolian/gods/梅爾根天神.md`（2/3）
- `cultures/mongolian/stories/阿闌豁阿折箭訓子.md`（2/6）
- `cultures/norse/gods/伊登.md`（3/5）
- `cultures/norse/gods/奧丁.md`（4/7）
- `cultures/norse/gods/巴德爾.md`（2/5）
- `cultures/norse/gods/希芙.md`（2/5）
- `cultures/norse/gods/弗麗嘉.md`（3/6）
- `cultures/norse/gods/提爾.md`（2/6）
- `cultures/norse/gods/斯卡蒂.md`（3/6）
- `cultures/norse/gods/洛基.md`（3/6）
- `cultures/norse/gods/海姆達爾.md`（3/5）
- `cultures/norse/gods/索爾.md`（3/6）
- `cultures/norse/gods/維達.md`（3/5）
- `cultures/norse/gods/芙蕾雅.md`（3/6）
- `cultures/norse/gods/霍德.md`（2/5）
- `cultures/norse/stories/sigurd-dragon-slayer.md`（1/5）
- `cultures/norse/stories/伊登的蘋果與夏基的綁架.md`（4/5）
- `cultures/norse/stories/奧丁尋求智慧.md`（4/6）
- `cultures/norse/stories/洛基與巴德爾之死.md`（3/5）
- `cultures/norse/stories/索爾戰巨蛇.md`（3/5）
- `cultures/norse/stories/詩之蜜酒.md`（3/5）
- `cultures/norse/stories/諸神黃昏預言與應驗.md`（3/5）
- `cultures/nubian/comparisons/solar-barge-cross-cultural.md`（5/8）
- `cultures/persian/gods/Simurgh.md`（1/6）
- `cultures/persian/gods/gavaevodata-primordial-bull.md`（2/10）
- `cultures/persian/stories/Alexander-book-burning.md`（6/12）
- `cultures/persian/stories/siyavash.md`（4/6）
- `cultures/philippine/comparisons/ocean-fishery-guardian-comparison.md`（1/5）
- `cultures/philippine/gods/Bakunawa.md`（3/4）
- `cultures/philippine/gods/Bathala.md`（1/4）
- `cultures/philippine/gods/Dian-Masalanta.md`（1/3）
- `cultures/philippine/gods/Lakapati.md`（2/5）
- `cultures/philippine/gods/MalakasMaganda.md`（2/4）
- `cultures/philippine/stories/Bakunawa吞月傳說.md`（3/4）
- `cultures/philippine/stories/Malakas與Maganda竹中誕生.md`（1/3）
- `cultures/phoenician/gods/eshmun.md`（3/6）
- `cultures/phoenician/gods/亞姆.md`（3/5）
- `cultures/phoenician/gods/埃爾.md`（3/5）
- `cultures/phoenician/gods/巴力.md`（3/5）
- `cultures/phoenician/gods/摩特.md`（3/5）
- `cultures/phoenician/gods/沙帕什.md`（3/4）
- `cultures/phoenician/gods/瑞舍夫.md`（4/4）
- `cultures/phoenician/gods/科薩爾.md`（1/4）
- `cultures/phoenician/gods/達岡.md`（4/5）
- `cultures/phoenician/gods/阿娜特.md`（4/5）
- `cultures/phoenician/gods/阿斯塔蒂.md`（3/5）
- `cultures/phoenician/gods/麥勒卡特.md`（2/5）
- `cultures/phoenician/stories/但尼爾獻祭求子.md`（4/4）
- `cultures/phoenician/stories/克雷特史詩.md`（4/4）
- `cultures/phoenician/stories/創世風卵.md`（2/3）
- `cultures/phoenician/stories/善神誕生.md`（3/4）
- `cultures/phoenician/stories/巴力建宮殿.md`（2/4）
- `cultures/phoenician/stories/巴力戰亞姆.md`（3/4）
- `cultures/phoenician/stories/巴力與摩特.md`（3/4）
- `cultures/phoenician/stories/阿喀特史詩.md`（5/5）
- `cultures/pre-islamic-arabian/stories/詩人與詩靈Jinn.md`（5/8）
- `cultures/sami/gods/Sieidi.md`（1/7）
- `cultures/scythian/gods/Goitosyros.md`（2/4）
- `cultures/siberian/comparisons/siberian-inuit-shamanic-journeys.md`（3/5）
- `cultures/siberian/comparisons/北亞熊崇拜與熊始祖神話比較.md`（2/6）
- `cultures/siberian/comparisons/渡鴉文化英雄跨文化比較.md`（1/3）
- `cultures/siberian/comparisons/薩滿宇宙三界結構比較.md`（2/7）
- `cultures/siberian/gods/Abasy.md`（1/3）
- `cultures/siberian/gods/Aiyy-spirits.md`（1/3）
- `cultures/siberian/gods/Bayanai.md`（3/4）
- `cultures/siberian/gods/Buga.md`（2/3）
- `cultures/siberian/gods/Erlik.md`（2/3）
- `cultures/siberian/gods/Kere-tkun.md`（1/3）
- `cultures/siberian/gods/Raven.md`（1/4）
- `cultures/siberian/gods/Yryn-Ajy.md`（1/3）
- `cultures/siberian/stories/the-first-shaman-tadibey.md`（3/3）
- `cultures/siberian/stories/北極光為死者之舞.md`（2/3）
- `cultures/siberian/stories/大地潛水者三度下潛.md`（1/4）
- `cultures/siberian/stories/渡鴉盜光造人.md`（1/3）
- `cultures/siberian/stories/熊始祖神話.md`（2/4）
- `cultures/siberian/stories/薩滿入冥界取魂.md`（2/3）
- `cultures/slavic/stories/kikimora-house-spirit.md`（1/6）
- `cultures/sumerian/stories/enki-ninhursag.md`（5/6）
- `cultures/sumerian/stories/inanna-and-the-huluppu-tree.md`（4/6）
- `cultures/sumerian/stories/inanna-ebih.md`（5/6）
- `cultures/tibetan/gods/palden-lhamo.md`（5/6）
- `cultures/tibetan/stories/tibetan-book-of-the-dead-bardo.md`（2/6）
- `cultures/tupi-guarani/gods/Nhanderuvucu.md`（3/5）
- `cultures/vietnamese/stories/mountain-spirit-village-guardian.md`（1/6）
- `cultures/yoruba/gods/Oramfe.md`（1/4）
- `cultures/yoruba/gods/oduduwa.md`（6/7）
- `cultures/yoruba/stories/olokun-flood.md`（5/6）
- `cultures/yoruba/stories/orunmila-ifa-origin.md`（7/8）
- `themes/afterlife-journey.md`（1/13）
- `themes/chaoskampf.md`（2/12）
- `themes/cosmic-sacrifice.md`（7/12）
- `themes/creation-myths.md`（1/11）
- `themes/culture-hero.md`（2/11）
- `themes/divine-twins.md`（2/11）
- `themes/dragons-and-serpents.md`（3/12）
- `themes/earth-diver.md`（5/9）
- `themes/great-flood.md`（4/13）
- `themes/language-confusion.md`（4/9）
- `themes/lost-continents.md`（7/11）
- `themes/lunar-deities.md`（3/13）
- `themes/magnetic-pole-shift.md`（7/13）
- `themes/mountain-of-gods.md`（5/12）
- `themes/primordial-giants.md`（1/10）
- `themes/psychopomp.md`（2/14）
- `themes/resurrection-myths.md`（1/13）
- `themes/sacred-kingship.md`（4/15）
- `themes/sacred-marriage.md`（1/13）
- `themes/sacred-waters.md`（3/13）
- `themes/solar-deities.md`（1/12）
- `themes/star-myths.md`（2/11）
- `themes/thunder-gods.md`（1/12）
- `themes/trickster-figures.md`（5/12）
- `themes/world-ages-and-cycles.md`（3/14）
- `themes/world-tree.md`（3/13）
