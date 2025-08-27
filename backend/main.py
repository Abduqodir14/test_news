from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.api import api_router
from app.core.database import engine
from app.models import news

news.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.project_name,
    description=settings.project_description,
    version=settings.version,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/")
async def root():
    return {"message": "News Portal API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
