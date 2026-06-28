from pathlib import Path

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DBConfig(BaseModel):
    host: str = "db"
    port: int = 5432
    name: str = "chat_diary"
    user: str = "chat"


class LLMConfig(BaseModel):
    model: str = "gpt-4o-mini"
    system_prompt: str = (
        "you are a gentle diary companion. reflect briefly and warmly on what is written."
    )
    context_limit: int = 50


class ChatConfig(BaseModel):
    temp_disappear_seconds: int = 60
    temp_opacity_pct: int = 60


class BackupConfig(BaseModel):
    dir: Path = Path("backups")
    interval_seconds: int = 3600
    filename: str = "chat_diary_latest.dump"


class APIConfig(BaseModel):
    cors_origins: list[str] = ["http://localhost:5173"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
        extra="ignore",
    )

    db: DBConfig = DBConfig()
    llm: LLMConfig = LLMConfig()
    chat: ChatConfig = ChatConfig()
    backup: BackupConfig = BackupConfig()
    api: APIConfig = APIConfig()


settings = Settings()
