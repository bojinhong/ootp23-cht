# ootp23-cht
OOTP 23 繁體中文化

## 原因
OOTP 23 的執行檔裡其實藏著中文（簡體）語言，只是預設不顯示。加上啟動參數 `enable_all_languages` 之後，語言選項就會出現中文，所以可以直接把遊戲內建的簡體中文改成繁體中文。

早期版本還沒找到這個參數，是參考日本網友製作日文版的流程 (https://reurl.cc/l9eyNv) ，把中文塞進韓文欄位、再把遊戲語言切成韓文來用。現在不需要這樣做了，簡單說明見最後面的「[舊流程](#舊流程)」。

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

### 寫死在執行檔裡的英文
上面這些名稱，加上其他寫死在 `ootp23_x64.exe` 裡的文字，光改 `data/` 的檔案沒辦法完全中文化，所以部分畫面可能還是會看到英文。本專案不修改、也不提供執行檔；如果介意的話，可以自己用 AI 協助修改你手上的執行檔，改之前記得先備份。

### 重新產生
譯名對照表是 `tools/world_names.tsv`。改譯名，或遊戲改版換了 `temp/world_default.xml` 之後，執行：
```
python3 tools/localize_world.py          # temp/world_default.xml -> data/database/world_default.xml
```

## 希望
大家如果對棒球有興趣，或是熟悉OOTP的遊戲內容，也煩請的大家一起來貢獻，想辦法弄出一個大家期盼已久的中文版 OOTP

## 舊流程
早期版本把中文放在韓文欄位（`<KR>`、`korean.xml`、`*_korean`），再把遊戲語言切成韓文，現在已經不用了。`tools/` 裡的 `merge_*.py`、`apply_zh.py` 和 [PROGRESS.md](PROGRESS.md) 都是那時留下的，請不要直接拿來處理 `data/` 底下的檔案。

需要舊版檔案或完整說明，可以看 [舊版的最後一個 commit](https://github.com/bojinhong/ootp23-cht/tree/c3abc38)。
