from fastapi import APIRouter

# 모듈 안에서 사용되는 공통 API를 작성 가능
student = APIRouter(
    prefix="/api/students",
    tags=["student"]
)

@student.get("/")
async def get_student():
    return{"message" : "학생입니다."}