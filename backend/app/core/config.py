from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path
from functools import lru_cache

BASE_DIR = Path(__file__).resolve().parents[3]
CONFIG_PATH = BASE_DIR / ".env"
print(CONFIG_PATH)
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file= CONFIG_PATH,
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    APP_NAME: str = Field(default="nexora-backend")
    APP_VERSION: str = Field(default="0.1.0")
    APP_ENV: str = Field(default="development")
    DEBUG: bool = Field(default=False)
    

    DATABASE_URL: str = Field(...)
    REDIS_URL: str = Field(...)
    QDRANT_URL: str = Field(...)
    MINIO_ENDPOINT: str = Field(...)
    MINIO_ACCESS_KEY: str = Field(...)
    MINIO_SECRET_KEY: str = Field(...)
    MINIO_BUCKET: str = Field(...)

settings = Settings()

@lru_cache
def get_settings() -> Settings:
    return Settings()