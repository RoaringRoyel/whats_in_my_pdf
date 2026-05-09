from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db, Chat
from app.models.schemas import ChatRequest, ChatResponse, SourceInfo
from app.rag.retriever import retrieve
from app.rag.generator import generate_answer, summarize_conversation
from app.memory.redis_memory import (
    save_message,
    get_recent_messages,
    get_summary,
    save_summary,
)
from loguru import logger

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    question = request.question.strip()
    session_id = request.session_id

    logger.info(f"Question received: {question}")

    memory_summary = get_summary(session_id)

    chunks, metadatas = retrieve(question)
    answer = generate_answer(
        question=question,
        context_chunks=chunks,
        memory_summary=memory_summary,
    )

    sources = [
        SourceInfo(document=m.get("document", ""), chunk=c[:200])
        for c, m in zip(chunks, metadatas)
    ]

    save_message(session_id, "user", question)
    save_message(session_id, "assistant", answer)

    recent_messages = get_recent_messages(session_id)
    updated_summary = summarize_conversation(memory_summary, recent_messages)
    save_summary(session_id, updated_summary)

    chat_log = Chat(question=question, answer=answer)
    db.add(chat_log)
    db.commit()

    return ChatResponse(answer=answer, sources=sources)