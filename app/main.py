import os
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from supabase import create_client, Client
from dotenv import load_dotenv

# 讀取環境變數
load_dotenv()

app = FastAPI(title="Number Monitor API")

# Supabase 設定
URL: str = os.getenv("SUPABASE_URL", "")
# 優先嘗試讀取 SERVICE_ROLE_KEY，若無則退而求其次使用 ANON_KEY
KEY: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("SUPABASE_ANON_KEY") or ""

# 只有在有金鑰時才初始化 Client，否則列印警告
supabase: Optional[Client] = None
if URL and KEY:
    try:
        supabase = create_client(URL, KEY)
    except Exception as e:
        print(f"Error initializing Supabase client: {e}")
else:
    print("Warning: SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY missing. Database functions will be unavailable.")

# 資料模型
class NumberItem(BaseModel):
    value: int

class NumberResponse(NumberItem):
    id: int
    created_at: str

# API 端點
@app.post("/api/numbers")
async def create_number(item: NumberItem):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized. Please check your environment variables.")
    try:
        response = supabase.table("numbers").insert({"value": item.value}).execute()
        # 回傳插入的第一筆資料
        inserted_data = response.data[0] if response.data else {}
        return {"status": "success", "data": inserted_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/numbers")
async def get_numbers(limit: int = 50):
    if not supabase:
        # 如果沒金鑰，回傳空清單避免前端報錯
        return []
    try:
        response = supabase.table("numbers") \
            .select("*") \
            .order("created_at", desc=True) \
            .limit(limit) \
            .execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/config")
async def get_config():
    return {
        "supabaseUrl": os.getenv("SUPABASE_URL"),
        "supabaseAnonKey": os.getenv("SUPABASE_ANON_KEY")
    }

@app.get("/admin", response_class=HTMLResponse)
async def admin_page():
    with open("static/admin.html", "r", encoding="utf-8") as f:
        return f.read()

# 掛載靜態檔案 (放在最後，避免與 API 衝突)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
