
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_ENV: str = "dev"
    SECRET_KEY: str = "change-me"
    LOG_LEVEL: str = "info"

    DATABASE_URL: str = "sqlite:///./avatarforge.db"
    REDIS_URL: str = "redis://localhost:6379/0"

    MEDIA_ROOT: str = "./media"

    MODEL_BACKEND: str = "DIFFUSERS"  # DIFFUSERS | AUTOMATIC1111 | COMFYUI | REPLICATE

    DIFFUSERS_MODEL: str = "SG161222/Real-Cartoon"
    DIFFUSERS_SAFETY_CHECKER: bool = False

    A1111_BASE_URL: str = "http://localhost:7860"
    COMFYUI_BASE_URL: str = "http://localhost:8188"

    REPLICATE_API_TOKEN: str | None = None
    REPLICATE_MODEL: str = "black-forest-labs/flux-1.1-pro"

    CORS_ALLOW_ORIGINS: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)

settings = Settings()
