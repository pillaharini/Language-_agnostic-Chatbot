from functools import lru_cache
from typing import List

try:
    # Preferred in this project – supports .env files cleanly
    from pydantic_settings import BaseSettings, SettingsConfigDict
except ImportError:
    from pydantic import BaseSettings  # type: ignore[assignment]
    SettingsConfigDict = dict  # fallback type to keep annotations simple

from dotenv import load_dotenv
import os

# Load .env file explicitly to handle various working directories
# load_dotenv() automatically searches up the directory tree
load_dotenv()



class Settings(BaseSettings):
    """
    Global application settings.
    Loads environment variables from:
    - .env in project root
    - .env in backend/ (if present)
    This makes it work whether you run commands from project root or backend/.
    """

    # pydantic-settings v2 style configuration
    model_config = SettingsConfigDict(
        case_sensitive=True,
    )
    PROJECT_NAME: str = "Language Agnostic Campus Chatbot"
    API_V1_STR: str = "/api"

    # Security
    SECRET_KEY: str = "CHANGE_ME_SECRET"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 8
    ADMIN_JWT_ALGORITHM: str = "HS256"

    # Database
    # Default to SQLite, but can be overridden by .env file
    # For MySQL: mysql+pymysql://username:password@host:port/database_name?charset=utf8mb4
    SQLALCHEMY_DATABASE_URI: str = (
        "sqlite:///./chatbot.db"  # Can be overridden by env for MySQL/Postgres
    )

    # CORS
    # Keep this as a simple string so .env can use BACKEND_CORS_ORIGINS=*
    # If you want multiple origins later, you can change this to a list
    # and set .env like: BACKEND_CORS_ORIGINS=["http://localhost:3000"]
    BACKEND_CORS_ORIGINS: str = "*"

    # NLP / Training
    INTENT_CONFIDENCE_THRESHOLD: float = 0.6
    MODEL_DIR: str = "models"
    
    # GROQ API
    GROQ_API_KEY: str = ""


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()


