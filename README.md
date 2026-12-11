# 法華經每日小語 Android APP

把網站 [lotus-daily-2027](https://github.com/Kennych2000/lotus-daily-2027)（https://kennych2000.github.io/lotus-daily-2027/）用 Capacitor 包成離線 Android APP：經文、字體與水墨繪圖都內建，不需網路。

## 下載安裝

最新版 APK：https://github.com/Kennych2000/lotus-daily-2027_APK/releases/tag/android-latest

1. 用手機瀏覽器打開上面的頁面，下載 `lotus-daily.apk`。
2. 打開檔案安裝；第一次需允許瀏覽器「安裝不明來源的應用程式」。
3. 新版直接覆蓋安裝即可。

## 更新

- APP 內容每次建置時從網站 repo 取最新的 `index.html` 與 `data.json`。
- 每天台灣時間凌晨 2 點自動檢查網站，有更新才重建，下載頁隨之換成新版。
- 想立刻更新：到本 repo 的 Actions →「建置 Android APK」按 **Run workflow**，約 2 分鐘完成。
- 推送到 `main` 也會自動建置並發佈。

## 檔案

- `build-www.mjs`：從 `site/` 產生 APP 用的 `www/`，把 Google 字型換成內建字型。
- `fonts/`：只含用到的字的裁切字型（OFL）；`tools/subset_fonts.py` 可重新產生。
- `resources/`、`tools/make_icon.py`：圖示與啟動畫面。
- `signing/`：自用簽章金鑰說明。
