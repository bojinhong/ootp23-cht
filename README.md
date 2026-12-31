# ootp23-cht
OOTP 23 繁體中文化

## 原因
OOTP 23 的執行檔裡其實藏著中文（簡體）語言，只是預設不顯示。加上啟動參數 `enable_all_languages` 之後，語言選項就會出現中文，所以可以直接把遊戲內建的簡體中文改成繁體中文。

早期版本還沒找到這個參數，是參考日本網友製作日文版的流程 (https://reurl.cc/l9eyNv) ，把中文塞進韓文欄位、再把遊戲語言切成韓文來用。現在不需要這樣做了，舊做法的說明留在最後面的「[舊流程](#舊流程借用韓文欄位)」供參考。

## Demo畫面
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo1.png)
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo2.png)
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo3.png)
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo4.png)
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo5.png)
![遊戲頁面](https://bojin-pdfserver.s3.ap-northeast-1.amazonaws.com/demo6.png)

## 使用方式
- Step 1: 安裝 Steam 版 OOTP 23，在遊戲的「內容 → 一般 → 啟動選項」填入 `enable_all_languages`
- Step 2: 找到 OOTP 23 的應用程式資料夾，把本專案 `data` 資料夾裡的檔案依照對應的位置放入並覆蓋（建議先備份原檔案，如中文化檔案導致遊戲損毀可用備份檔還原）
- Step 3: 執行 OOTP 23，在設定裡把語言改成**中文（Chinese）**，重新啟動遊戲就可以看到繁體中文版了

> 舊版說明是把語言改成韓文，新版請改選中文。選韓文會看到遊戲原本的韓文。

## 漢化方式
1. **把內建的簡體中文改成繁體中文**：只改中文欄位 `<CN>`／`<CNGROUP>`，其他語言（`EN`/`KR`/`ES`/`JP`）保持遊戲原樣。
2. **用詞改成台灣用語**：內建中文是中國大陸用語的機翻，只轉字不夠，還要換詞（設置→設定、聯賽→聯盟、經理→總教練），並修掉棒球術語的錯譯。
3. **補上原本漏掉的部分**：遊戲內建中文沒翻到、或根本沒有中文版的內容，另外補翻。

## 現況

| 檔案 | 內容 | 狀態 |
|---|---|---|
| `data/text/tutorial_data.xml` | 教學說明 | 已轉繁體、統一用詞；部分句子仍有機翻感，待對照英文潤稿 |
| `data/text/chinese.xml` | 比賽播報、新聞、球探報告等長文 | 沿用舊版 `korean.xml` 的繁體翻譯（上線的 4,345 筆） |
| `data/text/gui_translations.xml` | 遊戲介面文字 | 已把舊版 `<KR>` 的繁體翻譯搬進 `<CN>`（共 20,906 筆），已無簡體字，待進遊戲檢查 |
| `data/database/names.xml` | 人名字庫 | `<CN>` 已全部改回 `<EN>` 英文原名，待進遊戲檢查 |
| `data/database/schools.xml` | 學校資料 | 台灣（41）、日本（837）、韓國（129）學校的 `<NAME>` 已換成繁體中文，台灣的已在遊戲學校列表確認，日韓待檢查；其他國家維持英文 |
| `data/database/world_default.xml` | 世界地理 | 國家、國籍、主要州省縣、日韓台城市、地區已換成繁體中文，待進遊戲檢查；其他城市維持英文 |
| `data/fonts/font40/` | 中文字型 | 已放入 |

### 還要補的部分
以下是從執行檔和原始檔查到的，**尚未進遊戲驗證**：

- **提示、歷史回顧、傷病名稱**：遊戲會依語言讀取 `hints_%s.txt`、`historical_recaps_%s.txt`、`injuries_%s.txt`、`off_field_injuries_%s.txt`。舊版做的是 `_korean`，推測新版要改成 `_chinese`，內容可以沿用。

## 翻譯注意事項
- 介面文字請改 `<CN>` 裡面的字，不要動其他語言的標籤。
- `%d`、`%player`、`{nl}` 這類特殊符號請照 `<EN>` 原樣保留，不要翻譯或刪除，否則遊戲會把錯字印在畫面上。
- 既有的 `&amp;`、`&lt;`、`&#37;` 是 XML 逸出字元，請保留。

範例：
```
<HCS i="18722">
   <EN>%d other players</EN>
   <KR>...</KR>
   <ES>%d otros jugadores</ES>
   <JP>...</JP>
   <CN>%d 其他球員</CN>   ← 改這一行
</HCS>
```

- 棒球術語請統一：league = 聯盟、trade = 交易、manager = 總教練、tie = 平手、waiver = 讓渡。完整對照在 `tools/merge_gui.py` 的 `TERM_FIXES`。

## 人名字庫 names.xml
`data/database/names.xml` 不做中文翻譯，而是把 `<CN>` 直接換成 `<EN>` 的英文原名，因為遊戲內建的 `<CN>` 人名是機翻結果不堪使用（例：`A.C.` → `交流電`、`Aad` → `廣告`）。華人姓名和綽號也一樣顯示英文（`陳` → `Chen`）。

遊戲改版拿到新的原始檔時，把它放到 `temp/names.xml`，再執行以下指令即可重新產生：
```
python3 tools/localize_names.py          # temp/names.xml -> data/database/names.xml
python3 tools/localize_names.py --verify # 只檢查不寫檔
```
原始檔有 31 筆沒有 `<CN>` 標籤（多半是 `Postier` 到 `Poupko` 這段姓氏），工具會自動補上，內容同樣用 `<EN>` 英文原名。

## 學校資料 schools.xml
遊戲只認得韓文專用的 `*_KOREAN`，實測新增 `NAME_CHINESE` 標籤沒有效果，所以台灣、日本、韓國的學校直接把 `<NAME>` 換成中文。代價是切到其他語言時，這些學校也會顯示中文。

譯名對照表是 `tools/school_names.tsv`，備註欄寫「待確認」的是沒把握的譯名。改譯名，或遊戲改版換了 `temp/schools.xml` 之後，執行：
```
python3 tools/localize_schools.py        # temp/schools.xml -> data/database/schools.xml
```
學校資料會存進存檔，換檔後要開新遊戲（或在遊戲裡執行「重新匯入學校資料庫」）才看得到。球員歷史紀錄裡的校名是寫死的文字，仍會顯示英文。

## 世界地理 world_default.xml
選中文時遊戲讀的是 `name`／`short`／`dem`，不讀 `*_korean`，所以直接覆蓋這三個屬性。代價同樣是切到其他語言時也會顯示中文。

以下的 `name` **刻意保留英文，請不要改**，因為執行檔裡寫死了這些英文名稱：
- 30 個國家（台灣、日本、韓國、美國…）和檔頭註解點名的英格蘭：中文放在 `short`。
- `Tokyo` 和韓國職棒的城市（`Seoul`、`Busan`…）、`KOREA: …` 與 `AUTO-REGION: …` 地區、洲名、族裔。

譯名對照表是 `tools/world_names.tsv`。改譯名，或遊戲改版換了 `temp/world_default.xml` 之後，執行：
```
python3 tools/localize_world.py          # temp/world_default.xml -> data/database/world_default.xml
```

## 希望
大家如果對棒球有興趣，或是熟悉OOTP的遊戲內容，也煩請的大家一起來貢獻，想辦法弄出一個大家期盼已久的中文版 OOTP

## 舊流程（借用韓文欄位）
> 以下是舊版的做法，中文都放在韓文欄位（`<KR>`、`korean.xml`、`*_korean`），路徑也是舊的 `text/`、`database/`。
> 除了 `tools/localize_names.py`、`tools/localize_schools.py` 和 `tools/localize_world.py` 是新流程，`tools/` 裡的其他腳本和 [PROGRESS.md](PROGRESS.md) 目前仍是照這套流程寫的，**還沒改成新流程**，請不要直接拿來處理 `data/` 底下的檔案。
> 保留下來是因為翻譯規則、用詞統一和各檔案的坑仍然適用。

### 主要需要翻譯的檔案有兩個：
1. gui_translations.xml (這個檔案主要是遊戲介面的文字部分，大部分都有翻譯了，但有非常多的翻譯錯誤需要修改，請記得改KR韓文標籤裡面的文字，改成正確的中文翻譯)

目前五個段落都已經沒有韓文和簡體字，用詞也統一過一輪（見下面的「用詞統一」）。改完請跑 `python3 tools/merge_gui.py --verify` 確認，進度與待辦見 [PROGRESS.md](PROGRESS.md)。

範例：其中我們需要改的部分就是KR標籤 (```<KR>XXXX</KR>```) 裡面的字，如果有遇到%d這類的特殊符號請不要去改動它，只要改文字的部分就好。
```
<HCS i="18722">
   <EN>%d other players</EN>
   <DC></DC>
   <KR>%d 其他球員</KR>
   <ES>%d otros jugadores</ES>
   <JP>％d他のプレイヤー</JP>
   <CN>%d 其他球員</CN>
  </HCS>
 ```

2. korean.xml (這個檔案主要是比賽中的播報對話，還有遊戲介面裡面比較長的文字部分，都是英文的需要英翻中)

### 播報文字 korean.xml
遊戲的逐球播報現在有視覺化呈現，同一個情境不需要幾十種講法，所以 `tools/merge_korean.py` 每個 `<CAT>` 只留一筆 `<OBJ>` 上線，其餘一律**註解掉而不是刪掉**，之後想換講法或補翻譯，把註解拆開就能用。上線的敘述從 42,887 筆降到 4,345 筆，要翻的量少了九成。

保留規則：

1. 該分類有不帶 `<COND>` 的 OBJ → 只留一筆
2. 整個分類的 OBJ 都帶 `<COND>` → **每一種條件組合各留一筆**

第 2 條不能省。那 81 個分類的條件是帶語意的（季後賽領先／落後／平手、守備等級 1~20、教練風格…），collapse 成一句會變成講錯話。留下來的那筆會把 `usage_chance_for_game` / `only_once_per_x1` / `only_once_per_x2` 拿掉，否則整個分類只剩一句還限制一場只能用一次，會沒台詞可播。

中文以 OBJ id 對應搬過來，**連被註解掉的 OBJ 也會填中文**，所以既有翻譯不會因為某次精簡而消失。

```
python3 tools/merge_korean.py               # temp/english.xml + text -> text
python3 tools/merge_korean.py --verify      # 只檢查不寫檔
python3 tools/merge_korean.py --todo        # 列出還沒翻的（id + 英文）
```

XML 的註解不能出現連續兩個 `-`，而內文的破折號正是寫成 `--`，所以被註解起來的 OBJ 會在連續的 `-` 之間補一個空白。這只影響註解內容，上線的那筆不會被動到。

翻譯進度、剩下哪些沒翻、建議的處理順序，都記在 [PROGRESS.md](PROGRESS.md)。

`--todo` 會列出還沒翻的（`分類 id` + `OBJ id` + 英文），可以照分類分批處理。

### 介面文字 gui_translations.xml
`text/gui_translations.xml` 的 `<KR>` 由 `tools/merge_gui.py` 產生，規則依序是：

0. `TEAM_NAMES` / `TEAM_NICKNAMES` → 由「城市 + 綽號」兩張表組出中文（見下）
1. 程式裡的 `OVERRIDES` 有這個 `i` → 用人工翻譯（`<CN>` 是機翻、救不回來時走這條）
2. 舊檔的 `<KR>` 不是韓文、且不等於 `<CN>` → 保留舊檔的值（既有翻譯，或刻意留著的英文縮寫如 `%a OBP`、`AL`、`TFBL`）
3. `<CN>` 有中文 → 用 `<CN>` 轉繁體填入
4. 是韓文但 `<CN>` 沒中文可用 → 退回填 `<EN>`（如 `TOPPS`、`iPhone 13`）

規則 3、4 只套用在 `HARD_CODED_STRINGS` 與 `LEAGUE_NAMES`。

#### 球隊名稱怎麼組
`TEAM_NAMES` / `TEAM_NICKNAMES` 的 `<CN>` 是不能用的機翻（`Reading Fightin Phils` → 「閱讀格鬥菲爾斯」），所以不從 `<CN>` 來，改用 `TEAM_CITY`（城市）與 `TEAM_NICK`（綽號）兩張表去組：

```
TEAM_NAMES      = 城市中文 + 綽號中文     托萊多 + 泥母雞 -> 托萊多泥母雞
TEAM_NICKNAMES  = 綽號中文                              -> 泥母雞
```

綽號用「由右往左找最長的、在 `TEAM_NICK` 裡的字尾」來切，所以 `Round Rock Express` 會切成 `Round Rock` | `Express` 而不是 `Round` | `Rock Express`。農場隊 `Chicago N (AZL) Cubs Blue` 之類的另外處理成「芝加哥小熊藍 (AZL)」，NPB 的 `(Ni-Gun)` 則接成「二軍」。中職與明尼蘇達雙城不照這個規則，寫在 `TEAM_BY_I` 直接指定。

**組不出來就退回 `<EN>` 英文原名。** 歐洲各國聯盟那 69 支（`Sénart Templiers`、`Cardion Hrosi Brno Baseball`、`CBS Antorcha Valencia Beisbol`…）沒有通用中文譯名，硬翻只會變成自創名字，跟 `names.xml`、`schools.xml` 的處理原則一致。這也讓改版新增的球隊自動落在英文，不會生出亂翻的中文。`TEAM_ABBR` 是三碼英文縮寫，整段不動。

需要 opencc：
```
pip install opencc-python-reimplemented
python3 tools/merge_gui.py               # 基底 + text -> text
python3 tools/merge_gui.py --verify      # 只檢查不寫檔
```
遊戲改版時把新的原始檔放到 `temp/gui_translations.xml` 再執行同一行指令；沒有那個檔的話會拿 `text/gui_translations.xml` 自己當基底，等於就地把還沒中文化的部分補起來。其他標籤（`EN`/`DC`/`ES`/`JP`/`CN`）一律沿用基底，不做任何改動。

轉繁體用的是 opencc 的 `s2tw`（只換字不換詞）。

#### 用詞統一
`<CN>` 是中國大陸的機翻，s2tw 只換字不換詞，所以「設置／文件／激活／聯賽」這些詞會原封不動留著。程式裡的 `TERM_FIXES` 會在最後掃一遍，把整份檔案的用語拉到同一套；棒球術語一律跟 `text/korean.xml` 對齊（league = 聯盟、trade = 交易、manager = 總教練、tie = 平手、waiver = 讓渡）。

有些詞要看英文才知道怎麼翻：機翻把 message 和 news 都寫成「消息」（現在 news 才是「消息」，message 是「訊息」）、data 在成績欄位要留「數據」但在別處是「資料」、waiver 是「讓渡」而 release 是「釋出」。這幾條放在 `EN_TERM_FIXES`，會去讀那一筆的 `<EN>` 再決定。這裡沒用 `s2twp`，因為它會把不該換的地方一起換掉。

另外 `--verify` 會檢查 `<KR>` 的佔位符跟 `<EN>` 對不對得上。機翻常把 `%player` 翻成「%球員」、把 `%position` 拆成「% 職位」，或整個吃掉 `{nl}`，遊戲會直接把錯字印在畫面上；這類的 89 筆已經照英文補回去了。

### 學校資料 schools.xml
`database/schools.xml` 的四個 `*_KOREAN` 欄位有兩種來源：台灣、日本的學校是人工中文翻譯，其餘則退回英文原名。

遊戲改版時把新的原始檔放到 `temp/schools.xml`，執行以下指令會以新版原始檔為基底、把既有的中文翻譯合併回去：
```
python3 tools/merge_schools.py           # temp + database -> database/schools.xml
```
英文欄位（`CITY`/`NAME`/`NICK`/`ASSO`/`CONF` 等）一律沿用官方新版，不做任何改動。

### 世界地理資料 world_default.xml
`database/world_default.xml` 的 `name_korean` / `abbr_korean` / `dem_korean` / `short_korean` 四個屬性，處理原則與 schools.xml 相同：有人工中文翻譯的（國家、洲、族裔、台灣與日本的城市）保留中文，其餘退回英文原名。

遊戲改版時把新的原始檔放到 `temp/world_default.xml`，執行：
```
python3 tools/merge_world.py             # temp + database -> database/world_default.xml
```
英文屬性（`name`/`abbr`/`dem`/`short`）與經緯度、人口等資料一律沿用官方新版。本來就是拉丁字母、但刻意與英文不同的官方縮寫（例：`abbr="GUN" abbr_korean="GUM"`）會原樣保留，不會被覆蓋。

### 教學資料 tutorial_data.xml
`text/tutorial_data.xml` 的 `<KR>` 與 `<KRGROUP>` 已全部是中文，來源是 `<CN>`／`<CNGROUP>`（後者原為簡體，已轉繁體）加上少數人工改寫。

遊戲改版時把新的原始檔放到 `temp/tutorial_data.xml`，執行：
```
python3 tools/merge_tutorial.py          # temp + text -> text/tutorial_data.xml
```
其餘標籤（`EN`/`ES`/`JP`/`CN` 及各自的 GROUP）一律沿用官方新版。注意這個檔案有 6 筆標籤的值跨行、且值裡藏有 CRLF，處理時不能逐行取代。
