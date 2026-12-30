from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Multi-Domain LLM Agent", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    expose_headers=["X-Agent-Domain", "X-Agent-Model"],
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from api.routes import router
app.include_router(router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok", "domains": ["healthcare", "finance", "business", "coding"]}