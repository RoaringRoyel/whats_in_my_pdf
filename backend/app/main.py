from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import documents, chat
from app.db.database import init_db
from loguru import logger

app = FastAPI(title="AI Knowledge Assistant API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents.router)
app.include_router(chat.router)

@app.on_event("startup")
def on_startup():
    init_db()
    logger.info("Database initialized.")

@app.get("/health")
def health():
    return {"status": "ok"}