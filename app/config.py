from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Developer Landing API"
    DEBUG: bool = False

    OPENAI_API_KEY: str = ""
    AI_ENABLED: bool = True   
  
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_ENABLED: bool = True

    SMTP_HOST: str = "localhost"
    SMTP_PORT: int = 1025
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = "noreply@developer-landing.com"
    OWNER_EMAIL: str = "owner@example.com"

    RATE_LIMIT_MAX_REQUESTS: int = 5
    RATE_LIMIT_WINDOW_SECONDS: int = 60

    DATABASE_URL: str = "sqlite+aiosqlite:///data/app.db"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()