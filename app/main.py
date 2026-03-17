from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security.api_key import APIKeyHeader

from .routers import organizations, buildings, activities

API_KEY = "test-api-key"
api_key_header = APIKeyHeader(name="x-api-key", auto_error=True)

app = FastAPI(title="Organizations Directory API", version="1.0")

# Swagger에서 Authorize 버튼에 연결되는 Security 함수
def verify_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

# 라우터 등록
app.include_router(organizations.router, dependencies=[Depends(verify_key)])
app.include_router(buildings.router, dependencies=[Depends(verify_key)])
app.include_router(activities.router, dependencies=[Depends(verify_key)])