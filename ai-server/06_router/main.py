from fastapi import FastAPI
from pydantic import BaseModel
from routers import student_router, teacher_router

app = FastAPI()
# Router
# - API 핸들러의 모듈화
# - 재사용성이 높아진다.
# - 네임스페이스 관리
# - 미들웨어 추가 가능

app.include_router(student_router.student)
app.include_router(teacher_router.teacher)

@app.get("/")
async def root():
    return {"message":"안녕하세요"}

