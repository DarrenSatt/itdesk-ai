from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_environment: Literal["development", "test", "production"] = "development"
    app_version: str = "0.1.0"
    frontend_origins: list[str] = Field(default_factory=lambda: ["http://localhost:5173"])
    database_url: str | None = None
    supabase_url: str | None = None
    auth_issuer: str | None = None
    platform_user_id: str | None = None
    auth_audience: str = "authenticated"

    @field_validator("frontend_origins")
    @classmethod
    def restrict_origins(cls, origins: list[str]) -> list[str]:
        if not origins or any(
            not origin.startswith(("http://", "https://")) or "*" in origin for origin in origins
        ):
            raise ValueError("Explicit HTTP(S) origins are required")
        return origins

    @field_validator("database_url")
    @classmethod
    def validate_database(cls, value: str | None) -> str | None:
        if value and not value.startswith("postgresql+psycopg://"):
            raise ValueError("Use postgresql+psycopg:// for DATABASE_URL")
        return value or None


@lru_cache
def get_settings() -> Settings:
    return Settings()
