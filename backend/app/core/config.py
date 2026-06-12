from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    environment: str = "development"
    database_url: str = "postgresql+psycopg://pharma:pharma_dev_password@postgres:5432/pharma_ai"
    redis_url: str = "redis://redis:6379/0"
    secret_key: str = "development-only-insecure-secret-key-do-not-use-in-production"
    cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    model_config = SettingsConfigDict(env_prefix="PHARMA_AI_", env_file=".env")

    @field_validator("secret_key")
    @classmethod
    def validate_secret_key(cls, value: str, info: object) -> str:
        environment = getattr(info, "data", {}).get("environment", "development")
        if environment not in {"development", "test", "docker"}:
            if value == "development-only-insecure-secret-key-do-not-use-in-production" or len(value) < 32:
                msg = "PHARMA_AI_SECRET_KEY must be at least 32 characters in non-development environments"
                raise ValueError(msg)
        return value


settings = Settings()
