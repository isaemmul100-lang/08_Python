from fastapi import FastAPI
from app.core.config import settings
from app.routers import todo_router
from app.core.exceptions import register_exception_handlers

# 앱을 만들고 각 기능들을 등록하는 역할

app = FastAPI(title=settings.app_name)

app.include_router(todo_router.router)

register_exception_handlers(app) # 공통예외처리

@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}