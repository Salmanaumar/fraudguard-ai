from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI(title="FraudGuard AI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "FraudGuard AI is running ✅"}

@app.get("/health")
def health():
    return {"status": "healthy", "database": "connected"}

@app.get("/test-db")
def test_db():
    result = supabase.table("transactions").select("*").limit(1).execute()
    return {"status": "database working ✅", "data": result.data}