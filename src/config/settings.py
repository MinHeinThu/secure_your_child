from pydantic_settings import BaseSettings
from pydantic import SecretStr


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: SecretStr
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # When True, SQLAlchemy logs every SQL query to stdout.
    # SECURITY: Must be False in production — SQL logs can contain
    # PII (emails, phone numbers) from WHERE clauses.
    DEBUG: bool = True

    model_config = {"env_file": ".env"}


settings = Settings()