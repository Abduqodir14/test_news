from typing import List, Optional
from sqlalchemy import desc
from sqlalchemy.orm import Session
from app.models.news import News
from app.schemas.news import NewsCreate, NewsUpdate
from app.repositories.base import BaseRepository


class NewsRepository(BaseRepository[News, NewsCreate, NewsUpdate]):
    """Repository for news operations following Repository pattern"""
    
    def __init__(self, db: Session):
        super().__init__(News, db)
    
    def get_by_id(self, id: int) -> Optional[News]:
        """Get news by ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[News]:
        """Get all news with pagination, ordered by creation date"""
        return (
            self.db.query(self.model)
            .order_by(desc(self.model.created_at))
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_category(self, category: str, skip: int = 0, limit: int = 100) -> List[News]:
        """Get news by category"""
        return (
            self.db.query(self.model)
            .filter(self.model.category == category)
            .order_by(desc(self.model.created_at))
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def create(self, obj_in: NewsCreate) -> News:
        """Create new news article"""
        db_news = self.model(**obj_in.model_dump())
        self.db.add(db_news)
        self.db.commit()
        self.db.refresh(db_news)
        return db_news
    
    def update(self, id: int, obj_in: NewsUpdate) -> Optional[News]:
        """Update existing news article"""
        db_news = self.get_by_id(id)
        if not db_news:
            return None
        
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_news, field, value)
        
        self.db.commit()
        self.db.refresh(db_news)
        return db_news
    
    def delete(self, id: int) -> bool:
        """Delete news article"""
        db_news = self.get_by_id(id)
        if not db_news:
            return False
        
        self.db.delete(db_news)
        self.db.commit()
        return True
