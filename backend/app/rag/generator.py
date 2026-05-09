from openai import OpenAI
from app.core.config import settings
from loguru import logger

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)

SYSTEM_PROMPT = """
You are an AI knowledge assistant.

Rules:
1. Answer ONLY from the provided context and conversation summary.
2. Do NOT use outside knowledge.
3. If the answer is not found in the context, say:
   "Not found in the knowledge base."
4. Do not hallucinate.
5. Keep answers clear and concise.
6. Use conversation memory when relevant.
"""

MEMORY_SUMMARY_PROMPT = """
You are a conversation memory summarizer.

Your task:
- Summarize the important information from the conversation.
- Keep user goals, preferences, important facts, and context.
- Remove repetitive or unimportant details.
- Keep the summary concise and useful for future conversations.
"""

def summarize_conversation(
    old_summary: str,
    recent_messages: list
) -> str:
    """
    Updates conversation summary using recent messages.
    """

    try:
        messages_text = "\n".join([
            f"{msg['role']}: {msg['content']}"
            for msg in recent_messages
        ])

        prompt = f"""
Previous Summary:
{old_summary}

Recent Messages:
{messages_text}

Create an updated conversation summary.
"""

        response = client.chat.completions.create(
            model=settings.OPENROUTER_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": MEMORY_SUMMARY_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                },
            ],
            max_tokens=400,
            temperature=0.2,
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        logger.error(f"Conversation summary failed: {e}")
        return old_summary


def generate_answer(
    question: str,
    context_chunks: list,
    memory_summary: str = ""
) -> str:

    if not context_chunks:
        return "Not found in the knowledge base."

    context = "\n\n".join(context_chunks)

    user_message = f"""
Conversation Summary:
{memory_summary}

Knowledge Base Context:
{context}

Question:
{question}
"""

    try:
        response = client.chat.completions.create(
            model=settings.OPENROUTER_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_message
                },
            ],
            max_tokens=1000,
            temperature=0.2,
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        logger.error(f"LLM generation failed: {e}")
        return "An error occurred while generating the answer."