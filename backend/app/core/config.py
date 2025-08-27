import os
from typing import Optional, List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@localhost:5432/news_portal"
    api_v1_prefix: str = "/api/v1"
    project_name: str = "News Portal API"
    project_description: str = "News portal with automatic updates"
    version: str = "1.0.0"
    allowed_origins: str = "*"
    polling_interval: int = 10
    
    @property
    def allowed_origins_list(self) -> List[str]:
        if self.allowed_origins == "*":
            return ["*"]
        return [origin.strip() for origin in self.allowed_origins.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
