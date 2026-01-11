from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Plugin-Based SaaS Platform"
    API_V1_STR: str = "/api/v1"
    
    # Database
    # Default to sqlite for dev, but can be overridden by env var
    DATABASE_URL: str = "sqlite+aiosqlite:///./test.db" 
    
    # Plugins
    ENABLED_PLUGINS: List[str] = []

    class Config:
        case_sensitive = True

settings = Settings()
