from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str

    DATABASE_URL: str
    REDIS_URL: str

    QDRANT_URL: str
    QDRANT_COLLECTION: str

    AWS_REGION: str
    BEDROCK_MODEL_ID: str

    SARVAM_API_KEY: str = ""

    JINA_API_KEY: str = ""


model_config = SettingsConfigDict(
    env_file=BASE_DIR / ".env",
    extra="ignore",
)

settings = Settings()
