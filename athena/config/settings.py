from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="ATHENA_", env_file=".env")

    env: str = "development"
    log_level: str = "info"
    data_path: Path = Path("./data")

    # Hephaestus gateway (shared offline Qwen + Prepper Library / Maps / Kiwix).
    # The key is read from %USERPROFILE%\Hephaestus\keys\athena.key unless ATHENA_HEPHAESTUS_KEY is set.
    hephaestus_url: str = "http://127.0.0.1:8800"
    hephaestus_project: str = "athena"
    hephaestus_key: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
