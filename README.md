# 數字偵測即時監控系統 (FastAPI + Supabase)

本專案是一個基於 Python FastAPI 與 Supabase 的即時數據監控系統。
使用者可以輸入數字，而管理頁面會透過 Supabase Realtime 即時顯示數據並標示危險狀態。

## 功能特色
- **即時更新**: 使用 Supabase Realtime，無需重新整理即可看到新數據。
- **危險警示**: 當數值 >= 55 時，自動標示為紅色「危險」。
- **快速部署**: 支援 Render 一鍵部署。

## 目錄結構
- `app/main.py`: 後端 API 與靜態檔案服務。
- `static/`: 前端頁面 (HTML/CSS/JS)。
- `sql/init.sql`: Supabase 資料庫初始化腳本。
- `render.yaml`: Render 部署設定。

## 本機執行步驟
1. **安裝依賴**:
   ```bash
   pip install -r requirements.txt
   ```
2. **設定環境變數**:
   複製 `.env.example` 為 `.env` 並填入您的 Supabase 金鑰。
3. **啟動 API**:
   ```bash
   python app/main.py
   ```
4. **存取頁面**:
   - 輸入頁: `http://localhost:8000/`
   - 管理頁: `http://localhost:8000/admin`

## Supabase 設定步驟
1. 到 [Supabase Dashboard](https://supabase.com/) 建立新專案。
2. 開啟 **SQL Editor**，複製並執行 `sql/init.sql` 內容。
3. **重要**: 確保在 SQL Editor 執行了啟用 Realtime 的指令 (或在 Database -> Publications 手動開啟)。

## Render 部署步驟
1. 將此專案推送到您的 GitHub。
2. 在 Render 建立 **Blueprint**，連結您的 Repo。
3. Render 會自動讀取 `render.yaml` 並要求您填入環境變數。

## 安全性備註
- 目前管理頁面 (`/admin`) 為簡化版，尚未加入登入流程。
- 在正式環境，請在 Supabase 啟用適當的 RLS 政策。
