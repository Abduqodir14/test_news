# News Portal

Simple news portal with automatic updates and admin panel for content generation.

## Tech Stack

- **Backend**: Python + FastAPI
- **Database**: PostgreSQL
- **Frontend**: Vanilla JavaScript
- **Updates**: HTTP Polling
- **Deployment**: Docker + Docker Compose
- **Testing**: pytest

## Project Structure

```
backend/
├── app/
│   ├── core/                   # Core components
│   │   ├── config.py          # App configuration
│   │   └── database.py        # Database setup
│   ├── models/                # SQLAlchemy models
│   │   └── news.py
│   ├── schemas/               # Pydantic schemas
│   │   ├── common.py          # Common schemas
│   │   └── news.py            # News schemas
│   ├── repositories/          # Data access layer
│   │   ├── base.py
│   │   └── news.py
│   ├── services/              # Business logic
│   │   ├── base.py
│   │   ├── news.py
│   │   └── mock_generator.py  # Mock data generator
│   └── api/                   # API layer
│       └── v1/
│           ├── endpoints/
│           │   ├── news.py
│           │   └── admin.py
│           └── api.py
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── main.py
├── requirements.txt
└── Dockerfile
```

## Features

- News listing with pagination
- Category filtering
- Auto-refresh every 10 seconds
- Admin endpoints for generating mock news
- Full CRUD operations
- Responsive design
- Real-time notifications

## API Endpoints

### News
- `GET /api/v1/news/` - Get all news
- `GET /api/v1/news/{id}` - Get news by ID
- `GET /api/v1/news/category/{category}` - Get news by category
- `POST /api/v1/news/` - Create news
- `PUT /api/v1/news/{id}` - Update news
- `DELETE /api/v1/news/{id}` - Delete news

### Admin
- `POST /api/v1/admin/generate-news` - Generate single mock news
- `POST /api/v1/admin/generate-news/{count}` - Generate multiple mock news

## Quick Start

### Prerequisites
- Docker
- Docker Compose

### Running the Project

1. Clone and navigate to project directory:
```bash
cd itransition_test
```

2. Start with Docker Compose:
```bash
docker-compose up --build
```

3. Open in browser:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

### Initial Setup

Database starts empty. To generate test data:

1. Open frontend (http://localhost:3000)
2. Click "Generate News" button
3. Or use API directly:
```bash
curl -X POST http://localhost:8000/api/v1/admin/generate-news/10
```

## Development

### Running Tests

```bash
# Run tests in Docker
docker-compose run --rm backend python -m pytest tests/ -v
```

### Code Changes

The Docker setup includes volume mounting, so code changes are reflected automatically without rebuilding containers.

## Configuration

App uses Pydantic Settings for configuration management. Main settings in `app/core/config.py`:

- `DATABASE_URL` - Database connection URL
- `API_V1_PREFIX` - API v1 prefix (default `/api/v1`)
- `ALLOWED_ORIGINS` - CORS allowed origins
- `POLLING_INTERVAL` - Polling interval in seconds

Override via environment variables or `.env` file.

Run specific tests:
```bash
# News API tests
docker-compose run --rm backend python -m pytest tests/test_api.py -k "news" -v

# Admin API tests  
docker-compose run --rm backend python -m pytest tests/test_api.py -k "admin" -v
```

## Monitoring

### Docker logs:
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Database access:
```bash
docker-compose exec db psql -U postgres -d news_portal
```

### Service status:
```bash
docker-compose ps
```

## License

MIT License
