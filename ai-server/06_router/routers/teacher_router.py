from fastapi import APIRouter

# 모듈 안에서 사용되는 공통 API를 작성 가능
teacher = APIRouter(
    prefix="/api/teachers",
    tags=["teacher"]
)

@teacher.get("/")
async def get_teacher():
    return{"message" : "선생입니다."}