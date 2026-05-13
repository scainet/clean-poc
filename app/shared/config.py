"""Application configuration using Pydantic Settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with hardcoded defaults."""

    HARDCODED_USERNAME: str = "admin"
    HARDCODED_PASSWORD: str = "secret"


settings = Settings()
