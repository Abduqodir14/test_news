import pytest
from fastapi.testclient import TestClient

# News API Tests
def test_create_news(client, test_db):
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    response = client.post("/api/v1/news/", json=news_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == news_data["title"]
    assert data["content"] == news_data["content"]
    assert data["author"] == news_data["author"]
    assert data["category"] == news_data["category"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data

def test_get_news_list(client, test_db):
    # Create test news first
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    client.post("/api/v1/news/", json=news_data)
    
    response = client.get("/api/v1/news/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["title"] == news_data["title"]

def test_get_news_by_id(client, test_db):
    # Create test news first
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    create_response = client.post("/api/v1/news/", json=news_data)
    news_id = create_response.json()["id"]
    
    response = client.get(f"/api/v1/news/{news_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == news_id
    assert data["title"] == news_data["title"]

def test_get_news_by_id_not_found(client, test_db):
    response = client.get("/api/v1/news/999")
    assert response.status_code == 404
    data = response.json()
    assert "News article with ID 999 not found" in data["detail"]

def test_update_news(client, test_db):
    # Create test news first
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    create_response = client.post("/api/v1/news/", json=news_data)
    news_id = create_response.json()["id"]
    
    # Update the news
    update_data = {
        "title": "Updated Test News",
        "content": "Updated content"
    }
    response = client.put(f"/api/v1/news/{news_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["content"] == update_data["content"]
    assert data["author"] == news_data["author"]  # Should remain unchanged

def test_update_news_not_found(client, test_db):
    update_data = {
        "title": "Updated Test News"
    }
    response = client.put("/api/v1/news/999", json=update_data)
    assert response.status_code == 404
    data = response.json()
    assert "News article with ID 999 not found" in data["detail"]

def test_delete_news(client, test_db):
    # Create test news first
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    create_response = client.post("/api/v1/news/", json=news_data)
    news_id = create_response.json()["id"]
    
    # Delete the news
    response = client.delete(f"/api/v1/news/{news_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/api/v1/news/{news_id}")
    assert get_response.status_code == 404

def test_delete_news_not_found(client, test_db):
    response = client.delete("/api/v1/news/999")
    assert response.status_code == 404  # DELETE returns 404 if not found

def test_get_news_by_category(client, test_db):
    # Create news in different categories
    tech_news = {
        "title": "Tech News",
        "content": "Tech content",
        "author": "Tech Author",
        "category": "technology"
    }
    sports_news = {
        "title": "Sports News",
        "content": "Sports content",
        "author": "Sports Author",
        "category": "sports"
    }
    
    client.post("/api/v1/news/", json=tech_news)
    client.post("/api/v1/news/", json=sports_news)
    
    # Get tech news only
    response = client.get("/api/v1/news/category/technology")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "technology"

def test_get_news_pagination(client, test_db):
    # Create multiple news items
    for i in range(5):
        news_data = {
            "title": f"News {i}",
            "content": f"Content {i}",
            "author": f"Author {i}",
            "category": "technology"
        }
        client.post("/api/v1/news/", json=news_data)
    
    # Test pagination
    response = client.get("/api/v1/news/?skip=2&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

# Admin API Tests
def test_generate_single_news(client, test_db):
    response = client.post("/api/v1/admin/generate-news")
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert "title" in data
    assert "content" in data
    assert "author" in data
    assert "category" in data
    assert "created_at" in data
    assert "updated_at" in data

def test_generate_multiple_news(client, test_db):
    response = client.post("/api/v1/admin/generate-news/5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 5
    for news in data:
        assert "id" in news
        assert "title" in news
        assert "content" in news

def test_generate_multiple_news_invalid_count_zero(client, test_db):
    response = client.post("/api/v1/admin/generate-news/0")
    assert response.status_code == 422

def test_generate_multiple_news_invalid_count_negative(client, test_db):
    response = client.post("/api/v1/admin/generate-news/-1")
    assert response.status_code == 422

def test_generate_multiple_news_too_many(client, test_db):
    response = client.post("/api/v1/admin/generate-news/51")
    assert response.status_code == 422

# Validation Tests
def test_create_news_invalid_data(client, test_db):
    # Missing required fields
    news_data = {
        "title": "Test News"
        # Missing content, author, category
    }
    response = client.post("/api/v1/news/", json=news_data)
    assert response.status_code == 422

def test_create_news_empty_title(client, test_db):
    news_data = {
        "title": "",
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    response = client.post("/api/v1/news/", json=news_data)
    assert response.status_code == 422

def test_create_news_title_too_long(client, test_db):
    news_data = {
        "title": "x" * 256,  # Exceeds MAX_TITLE_LENGTH (255)
        "content": "This is test content",
        "author": "Test Author",
        "category": "technology"
    }
    response = client.post("/api/v1/news/", json=news_data)
    assert response.status_code == 422

def test_create_news_invalid_category(client, test_db):
    news_data = {
        "title": "Test News",
        "content": "This is test content",
        "author": "Test Author",
        "category": "invalid_category"
    }
    response = client.post("/api/v1/news/", json=news_data)
    assert response.status_code == 422  # Category validation is now enforced
