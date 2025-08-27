from abc import ABC, abstractmethod
from typing import Generic, TypeVar, Optional, List
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")
ResponseSchemaType = TypeVar("ResponseSchemaType")


class BaseService(Generic[ModelType, CreateSchemaType, UpdateSchemaType, ResponseSchemaType], ABC):
    """Base service class following Service pattern"""
    
    def __init__(self, db: Session):
        self.db = db
    
    @abstractmethod
    def get_by_id(self, id: int) -> Optional[ResponseSchemaType]:
        """Get entity by ID"""
        pass
    
    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[ResponseSchemaType]:
        """Get all entities"""
        pass
    
    @abstractmethod
    def create(self, obj_in: CreateSchemaType) -> ResponseSchemaType:
        """Create new entity"""
        pass
    
    @abstractmethod
    def update(self, id: int, obj_in: UpdateSchemaType) -> Optional[ResponseSchemaType]:
        """Update existing entity"""
        pass
    
    @abstractmethod
    def delete(self, id: int) -> bool:
        """Delete entity"""
        pass
