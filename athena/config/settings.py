from functools import lru_cache
from pathlib import Path
from pydantic import BaseSettings


class Settings(BaseSettings):
    env: str = "development"
    log_level: str = "info"
    data_path: Path = Path("./data")

    class Config:
        env_prefix = "ATHENA_"
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()

