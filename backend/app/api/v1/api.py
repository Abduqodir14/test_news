from fastapi import APIRouter
from app.api.v1.endpoints import news, admin

api_router = APIRouter()

api_router.include_router(news.router, prefix="/news", tags=["news"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
