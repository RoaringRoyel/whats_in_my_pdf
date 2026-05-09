from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENROUTER_API_KEY: str
    OPENROUTER_MODEL: str = "google/gemini-2.5-flash"
    DATABASE_URL: str = "sqlite:///./knowledge.db"
    SECRET_KEY: str = "changeme"
    UPLOAD_DIR: str = "uploads"
    CHROMA_DIR: str = "chroma_db"
    REDIS_URL: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"

settings = Settings()