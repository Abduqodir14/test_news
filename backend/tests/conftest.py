import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.core.database import get_db, Base
from app.models.news import News
from main import app

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

@pytest.fixture(scope="function")
def test_db():
    engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def override_get_db():
        try:
            db = TestingSessionLocal()
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    
    yield engine
    
    # Cleanup
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    
    # Remove test database file
    import os
    if os.path.exists("./test.db"):
        os.remove("./test.db")
    
    # Clear dependency override
    if get_db in app.dependency_overrides:
        del app.dependency_overrides[get_db]

@pytest.fixture
def client(test_db):
    with TestClient(app) as test_client:
        yield test_client

@pytest.fixture
def sample_news_data():
    return {
        "title": "Test News Article",
        "content": "This is a test news article content.",
        "author": "Test Author",
        "category": "technology"
    }
