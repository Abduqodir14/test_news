from typing import List
from fastapi import APIRouter, Depends, status, Path
from app.core.dependencies import get_news_service
from app.core.exceptions import BadRequestError
from app.services.news import NewsService
from app.services.mock_generator import MockNewsGenerator
from app.schemas.news import NewsResponse

router = APIRouter()


@router.post("/generate-news", response_model=NewsResponse, status_code=status.HTTP_201_CREATED)
async def generate_mock_news(service: NewsService = Depends(get_news_service)):
    mock_news = MockNewsGenerator.generate_mock_news()
    return service.create(mock_news)


@router.post("/generate-news/{count}", response_model=List[NewsResponse])
async def generate_multiple_news(
    count: int = Path(..., ge=1, le=50),
    service: NewsService = Depends(get_news_service)
):
    created_news = []
    
    for _ in range(count):
        mock_news = MockNewsGenerator.generate_mock_news()
        news = service.create(mock_news)
        created_news.append(news)
    
    return created_news
