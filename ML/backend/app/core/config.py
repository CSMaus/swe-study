from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    mcq_dir: Path = Path("data/mcq")
    open_dir: Path = Path("data/open_q")
    options_min: int = 3
    options_max: int = 4
    mcq_per_leaf: int = 2
    open_per_leaf: int = 1
    gen_provider: str = "openai"
    gen_model: str = ""


settings = Settings()
