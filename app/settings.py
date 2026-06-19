from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "sqlite:///./eshop.db"
    secret_key: str = "change-me-in-production"
    debug: bool = True
    log_level: str = "INFO"
    app_name: str = "eShop"
    backup_interval_hours: int = 24
    low_stock_threshold: int = 5

    model_config = ConfigDict(env_file=".env", extra="ignore")

settings = Settings()
