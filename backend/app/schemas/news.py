from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, field_validator
from app.schemas.common import ParameterDefinition, EndpointParameters, EndpointConfig, HttpMethod, ParamLocation
from app.core.constants import VALID_CATEGORIES, MAX_TITLE_LENGTH, MAX_CONTENT_LENGTH, MAX_AUTHOR_LENGTH


class NewsBase(BaseModel):
    title: str
    content: str
    author: str
    category: str


class NewsCreate(NewsBase):
    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        if len(v) > MAX_TITLE_LENGTH:
            raise ValueError(f'Title cannot exceed {MAX_TITLE_LENGTH} characters')
        return v.strip()
    
    @field_validator('content')
    @classmethod
    def validate_content(cls, v):
        if not v or not v.strip():
            raise ValueError('Content cannot be empty')
        if len(v) > MAX_CONTENT_LENGTH:
            raise ValueError(f'Content cannot exceed {MAX_CONTENT_LENGTH} characters')
        return v.strip()
    
    @field_validator('author')
    @classmethod
    def validate_author(cls, v):
        if not v or not v.strip():
            raise ValueError('Author cannot be empty')
        if len(v) > MAX_AUTHOR_LENGTH:
            raise ValueError(f'Author cannot exceed {MAX_AUTHOR_LENGTH} characters')
        return v.strip()
    
    @field_validator('category')
    @classmethod
    def validate_category(cls, v):
        if v not in VALID_CATEGORIES:
            raise ValueError(f'Category must be one of: {", ".join(VALID_CATEGORIES)}')
        return v


class NewsUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    category: Optional[str] = None


class NewsResponse(NewsBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Endpoint configurations using the proper structure
NEWS_ENDPOINTS_CONFIG = [
    EndpointConfig(
        name="get_all_news",
        description="Get all news articles with pagination",
        path="/news/",
        method=HttpMethod.GET,
        parameter_definitions=[
            ParameterDefinition(
                name="skip",
                data_type="integer",
                description="Number of items to skip",
                is_optional=True,
                location=ParamLocation.QUERY
            ),
            ParameterDefinition(
                name="limit",
                data_type="integer", 
                description="Maximum number of items to return",
                is_optional=True,
                location=ParamLocation.QUERY
            )
        ],
        parameters=EndpointParameters(
            type="object",
            properties={
                "skip": {"type": "integer", "minimum": 0, "default": 0},
                "limit": {"type": "integer", "minimum": 1, "maximum": 100, "default": 20}
            },
            required=[],
            additionalProperties=False
        )
    ),
    EndpointConfig(
        name="get_news_by_id",
        description="Get news article by ID",
        path="/news/{news_id}",
        method=HttpMethod.GET,
        parameter_definitions=[
            ParameterDefinition(
                name="news_id",
                data_type="integer",
                description="News article ID",
                is_optional=False,
                location=ParamLocation.PATH
            )
        ],
        parameters=EndpointParameters(
            type="object",
            properties={
                "news_id": {"type": "integer", "minimum": 1}
            },
            required=["news_id"],
            additionalProperties=False
        )
    ),
    EndpointConfig(
        name="create_news",
        description="Create new news article",
        path="/news/",
        method=HttpMethod.POST,
        parameter_definitions=[
            ParameterDefinition(
                name="title",
                data_type="string",
                description="News title",
                is_optional=False,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="content",
                data_type="string",
                description="News content",
                is_optional=False,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="author",
                data_type="string",
                description="News author",
                is_optional=False,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="category",
                data_type="string",
                description="News category",
                is_optional=False,
                location=ParamLocation.BODY
            )
        ],
        parameters=EndpointParameters(
            type="object",
            properties={
                "title": {"type": "string", "minLength": 1, "maxLength": 255},
                "content": {"type": "string", "minLength": 1},
                "author": {"type": "string", "minLength": 1, "maxLength": 100},
                "category": {"type": "string", "minLength": 1, "maxLength": 50}
            },
            required=["title", "content", "author", "category"],
            additionalProperties=False
        )
    ),
    EndpointConfig(
        name="update_news",
        description="Update existing news article",
        path="/news/{news_id}",
        method=HttpMethod.PUT,
        parameter_definitions=[
            ParameterDefinition(
                name="news_id",
                data_type="integer",
                description="News article ID",
                is_optional=False,
                location=ParamLocation.PATH
            ),
            ParameterDefinition(
                name="title",
                data_type="string",
                description="News title",
                is_optional=True,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="content",
                data_type="string",
                description="News content",
                is_optional=True,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="author",
                data_type="string",
                description="News author",
                is_optional=True,
                location=ParamLocation.BODY
            ),
            ParameterDefinition(
                name="category",
                data_type="string",
                description="News category",
                is_optional=True,
                location=ParamLocation.BODY
            )
        ],
        parameters=EndpointParameters(
            type="object",
            properties={
                "news_id": {"type": "integer", "minimum": 1},
                "title": {"type": "string", "minLength": 1, "maxLength": 255},
                "content": {"type": "string", "minLength": 1},
                "author": {"type": "string", "minLength": 1, "maxLength": 100},
                "category": {"type": "string", "minLength": 1, "maxLength": 50}
            },
            required=["news_id"],
            additionalProperties=False
        )
    ),
    EndpointConfig(
        name="delete_news",
        description="Delete news article",
        path="/news/{news_id}",
        method=HttpMethod.DELETE,
        parameter_definitions=[
            ParameterDefinition(
                name="news_id",
                data_type="integer",
                description="News article ID",
                is_optional=False,
                location=ParamLocation.PATH
            )
        ],
        parameters=EndpointParameters(
            type="object",
            properties={
                "news_id": {"type": "integer", "minimum": 1}
            },
            required=["news_id"],
            additionalProperties=False
        )
    )
]
