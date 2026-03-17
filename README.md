
# Organizations Directory API (Test Task)

Stack:
FastAPI + SQLAlchemy + Alembic + PostgreSQL + Docker

Features:
- Organizations by building
- Organizations by activity (tree search)
- Search by organization name
- Radius geo search
- Bounding box geo search
- Activity hierarchy with max depth = 3
- API Key authentication
- Swagger documentation

Run:

docker-compose up --build

Docs:
http://localhost:8000/docs

Header:
x-api-key: test-api-key
