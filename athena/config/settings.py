from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="ATHENA_", env_file=".env")

    env: str = "development"
    log_level: str = "info"
    data_path: Path = Path("./data")

    # Local Brain gateway (shared offline Qwen + Prepper Library / Maps / Kiwix).
    # The key is read from %USERPROFILE%\LocalAI\keys\athena.key unless ATHENA_BRAIN_KEY is set.
    brain_url: str = "http://127.0.0.1:8800"
    brain_project: str = "athena"
    brain_key: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
