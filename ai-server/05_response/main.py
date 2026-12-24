from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"안녕하세요"}

# 응답
# 함수의 반환 타입으로 응답 타입을 지정할 수 있다.
# - 자동 검증 : 응답 데이터가 지정된 모델과 일치하는지 검증
# - 자동 변환 : 응답 데이터를 지정된 모델의 형식으로 변환
# - 문서화    : API 문서에 응답 구조가 명확히 표시됨
class Teacher(BaseModel):
    name: str
    teacher_id: int
    nickname: str

@app.get("/teachers/{teacher_id}")
async def get_teacher(teacher_id: int) -> Teacher:
    return Teacher(
        name = "spring",
        teacher_id=teacher_id,
        nickname="bee"
    )