from pathlib import Path
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "Algoritma Site API"
    api_v1_prefix: str = "/api"
    database_url: str = Field(..., alias="DATABASE_URL")
    secret_key: str = Field(..., alias="SECRET_KEY")
    access_token_expire_minutes: int = 60 * 24
    cors_origins: List[str] = Field(default_factory=list, alias="CORS_ORIGINS")
    admin_email: str = Field(default="admin@local", alias="ADMIN_EMAIL")
    admin_password: str = Field(default="Admin123!", alias="ADMIN_PASSWORD")
    auto_seed: bool = Field(default=False, alias="AUTO_SEED")
    ap_view_points: int = Field(default=2, alias="AP_VIEW_POINTS")
    ap_copy_points: int = Field(default=10, alias="AP_COPY_POINTS")
    comment_min_points: int = Field(default=30, alias="COMMENT_MIN_POINTS")

    class Config:
        env_file = BASE_DIR / ".env"
        extra = "ignore"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_origins(cls, value):
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


settings = Settings()
