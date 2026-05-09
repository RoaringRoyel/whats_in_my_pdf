from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChatRequest(BaseModel):
    question: str
    session_id: str = "default"

class SourceInfo(BaseModel):
    document: str
    chunk: str

class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceInfo] = []

class DocumentOut(BaseModel):
    id: int
    filename: str
    created_at: datetime

    class Config:
        from_attributes = True