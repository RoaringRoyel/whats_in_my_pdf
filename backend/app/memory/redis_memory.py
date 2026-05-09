import redis
import json
from app.core.config import settings

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)

def chat_key(session_id: str):
    return f"chat:{session_id}:messages"

def summary_key(session_id: str):
    return f"chat:{session_id}:summary"

def save_message(session_id: str, role: str, content: str):
    redis_client.rpush(
        chat_key(session_id),
        json.dumps({"role": role, "content": content})
    )

def get_recent_messages(session_id: str, limit: int = 6):
    messages = redis_client.lrange(chat_key(session_id), -limit, -1)
    return [json.loads(m) for m in messages]

def save_summary(session_id: str, summary: str):
    redis_client.set(summary_key(session_id), summary)

def get_summary(session_id: str):
    return redis_client.get(summary_key(session_id)) or ""