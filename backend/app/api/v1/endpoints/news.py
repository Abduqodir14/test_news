from typing import List
from fastapi import APIRouter, Depends, status
from app.core.dependencies import get_news_service
from app.core.exceptions import NewsNotFoundError
from app.services.news import NewsService
from app.schemas.news import NewsCreate, NewsUpdate, NewsResponse

router = APIRouter()


@router.get("/", response_model=List[NewsResponse])
async def get_all_news(
    skip: int = 0,
    limit: int = 100,
    service: NewsService = Depends(get_news_service)
):
    return service.get_all(skip=skip, limit=limit)


@router.get("/{news_id}", response_model=NewsResponse)
async def get_news_by_id(
    news_id: int,
    service: NewsService = Depends(get_news_service)
):
    news = service.get_by_id(news_id)
    if not news:
        raise NewsNotFoundError(news_id)
    return news


@router.get("/category/{category}", response_model=List[NewsResponse])
async def get_news_by_category(
    category: str,
    skip: int = 0,
    limit: int = 100,
    service: NewsService = Depends(get_news_service)
):
    return service.get_by_category(category, skip=skip, limit=limit)


@router.post("/", response_model=NewsResponse, status_code=status.HTTP_201_CREATED)
async def create_news(
    news_data: NewsCreate,
    service: NewsService = Depends(get_news_service)
):
    return service.create(news_data)


@router.put("/{news_id}", response_model=NewsResponse)
async def update_news(
    news_id: int,
    news_data: NewsUpdate,
    service: NewsService = Depends(get_news_service)
):
    news = service.update(news_id, news_data)
    if not news:
        raise NewsNotFoundError(news_id)
    return news


@router.delete("/{news_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_news(
    news_id: int,
    service: NewsService = Depends(get_news_service)
):
    if not service.delete(news_id):
        raise NewsNotFoundError(news_id)
