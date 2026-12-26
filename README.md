# WealthPilot TW — 個人資產配置、台股盤後估價與一鍵記帳 PWA

部署到 **GitHub Pages** 後即成為您的專屬永久理財 App：
- **永久本機存檔**：所有銀行餘額、持股股數、均價與消費明細皆保存在您的手機／電腦瀏覽器中，關閉分頁不會消失，且**不會**把私人資產暴露在公開 GitHub 儲存庫。
- **每日盤後自動更新台股現價**：內建 GitHub Actions，每個交易日台灣時間 14:30 自動從台灣證交所（TWSE）與櫃買中心（TPEx）官方 OpenAPI 抓取全市場收盤價寫入 `prices.json`，網頁一開啟即自動刷新市值與未實現損益。
- **一鍵貼上盤後報告**：支援直接貼上 6 欄 CSV（`代號,名稱,分類,股數,均價,現價`）或 2 欄快更（`代號 現價`）。
- **Apple Pay 自動記帳**：支援透過 URL 參數串接 iPhone「捷徑」交易自動化。

## 5 分鐘部署步驟

1. **建立 GitHub 儲存庫**：在 GitHub 建立一個新的公開儲存庫（例如 `wealthpilot-tw`）。
2. **上傳全部檔案**：解壓縮本套件後，將資料夾內所有檔案（**務必包含隱藏資料夾 `.github/workflows/update-prices.yml`**）推送或上傳到 `main` 分支根目錄。
3. **開啟 GitHub Pages**：進入儲存庫 `Settings` → `Pages` → `Source` 選 `Deploy from a branch` → 選 `main` 與 `/ (root)` → 按 `Save`。約 1 分鐘後即可開啟 `https://<您的帳號>.github.io/wealthpilot-tw/`。
4. **啟用盤後自動更新股價**：
   - 進入 `Settings` → `Actions` → `General` → 最下方 `Workflow permissions` 勾選 **Read and write permissions** → `Save`。
   - 進入 `Actions` 分頁 → 點左側 `Update Taiwan Stock Prices` → 點右側 `Run workflow` 手動測試一次，完成後 `prices.json` 就會自動寫入最新收盤價。
5. **加入 iPhone 主畫面**：用 iPhone Safari 開啟您的 GitHub Pages 網址 → 點底部「分享」→「加入主畫面」，即可像原生 App 一樣全螢幕使用與永久存檔。

## iPhone Apple Pay 自動記帳（捷徑）設定

1. 開啟 iPhone「捷徑」App → 切換至「自動化」→ 點右上角 `+` → 選「交易」。
2. 勾選要追蹤的 Apple Pay 卡片 → 選擇「立即執行」→ 下一步 → 新增空白自動化。
3. 加入「打開 URL」動作，填入：
   `https://<您的帳號>.github.io/wealthpilot-tw/?quick=1&amt=[交易金額]&merchant=[商家]&method=Apple%20Pay&cat=飲食`
   （將 `[交易金額]` 與 `[商家]` 替換為「捷徑輸入」對應變數；開頁自動入帳後會自動清除網址參數，重整不會重複記帳。）
