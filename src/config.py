from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

    telegram_bot_token: str = Field(alias='TELEGRAM_BOT_TOKEN')
    ai_api_key: str = Field(default='', alias='AI_API_KEY')
    ai_base_url: str = Field(default='', alias='AI_BASE_URL')
    ai_model: str = Field(default='', alias='AI_MODEL')
    vision_model: str = Field(default='', alias='VISION_MODEL')
    transcribe_model: str = Field(default='', alias='TRANSCRIBE_MODEL')
    database_url: str = Field(default='sqlite+aiosqlite:///./data/app.db', alias='DATABASE_URL')
    env: str = Field(default='local', alias='ENV')
    log_level: str = Field(default='INFO', alias='LOG_LEVEL')


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
