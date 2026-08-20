"""Application Configuration and Environment Settings using Pydantic Settings."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings with environment variable override support."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # General App Config
    app_name: str = "FinDNA AI Backend"
    app_version: str = "1.0.0"
    environment: str = Field(
        default="development", description="development | staging | production"
    )
    debug: bool = False

    # Server Config
    host: str = "0.0.0.0"
    port: int = 8000
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
    ]

    # Database Config
    database_url: str = Field(
        default="sqlite+aiosqlite:///:memory:",
        description="SQLAlchemy async connection URI (SQLite in-memory default for testability, or PostgreSQL)",
    )
    db_echo: bool = False

    # AI Engine Config
    llm_api_key: str | None = Field(default=None, description="LLM provider API key")
    llm_model: str = "gemini-1.5-pro"

    # Security & Compliance
    secret_key: str = "findna-cimb-secret-development-key-32chars"
    token_expiry_minutes: int = 60 * 24  # 24 hours


@lru_cache
def get_settings() -> Settings:
    """Returns cached settings singleton instance."""
    return Settings()
