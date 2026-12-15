from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """App settings, read from environment variables (DATABASE_URL, CORS_ORIGINS)."""

    database_url: str
    cors_origins: list[str] = ["http://localhost:3000"]


settings = Settings()
