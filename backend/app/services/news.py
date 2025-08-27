from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories.news import NewsRepository
from app.schemas.news import NewsCreate, NewsUpdate, NewsResponse
from app.models.news import News
from app.services.base import BaseService


class NewsService(BaseService[News, NewsCreate, NewsUpdate, NewsResponse]):
    def __init__(self, db: Session):
        super().__init__(db)
        self.repository = NewsRepository(db)
    
    def get_by_id(self, id: int) -> Optional[NewsResponse]:
        news = self.repository.get_by_id(id)
        return NewsResponse.model_validate(news) if news else None
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[NewsResponse]:
        news_list = self.repository.get_all(skip, limit)
        return [NewsResponse.model_validate(news) for news in news_list]
    
    def get_by_category(self, category: str, skip: int = 0, limit: int = 100) -> List[NewsResponse]:
        news_list = self.repository.get_by_category(category, skip, limit)
        return [NewsResponse.model_validate(news) for news in news_list]
    
    def create(self, obj_in: NewsCreate) -> NewsResponse:
        news = self.repository.create(obj_in)
        return NewsResponse.model_validate(news)
    
    def update(self, id: int, obj_in: NewsUpdate) -> Optional[NewsResponse]:
        news = self.repository.update(id, obj_in)
        return NewsResponse.model_validate(news) if news else None
    
    def delete(self, id: int) -> bool:
        return self.repository.delete(id)
