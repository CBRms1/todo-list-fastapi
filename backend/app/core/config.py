from functools import lru_cache
from typing import Annotated
from pydantic import StringConstraints, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

NonEmptyStr = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    database_url: NonEmptyStr
    secret_key: SecretStr
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()