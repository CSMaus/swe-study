from pathlib import Path

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class LLMConfig(BaseModel):
    model: str = "gpt-4o-2024-08-06"


class GenerationConfig(BaseModel):
    mcq_dir: Path = Path("data/mcq")
    open_dir: Path = Path("data/open_q")
    options_min: int = 3
    options_max: int = 4
    mcq_per_leaf: int = 2
    open_per_leaf: int = 1


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
        extra="ignore",
    )

    llm: LLMConfig = LLMConfig()
    generation: GenerationConfig = GenerationConfig()


settings = Settings()
