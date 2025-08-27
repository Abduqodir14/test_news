from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.news import NewsService
from app.services.mock_generator import MockNewsGenerator


def get_news_service(db: Session = Depends(get_db)) -> NewsService:
    return NewsService(db)


def get_mock_generator() -> MockNewsGenerator:
    return MockNewsGenerator()
