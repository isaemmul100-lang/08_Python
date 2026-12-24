from enum import StrEnum
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"안녕하세요"}

# 경로매개변수
# URL의 일부로 /item/1
# 파이썬 표준타입을 이용해서 경로매개변수의 타입을 점증해준다.
@app.get("/items/{item_id}")
async def read_item(item_id: int): # 타입힌트 적용 (fastapi가 검증해줌 - 문자 입력시 error메세지 출력)
    # 소스코드 연결
    return {"item_id":item_id}

class Teacher(StrEnum):
    bear = "곰"
    gorilla = "고릴라"

# fastAPI 사용 시 주의할 사항
# api의 경로동작은 순차적으로 진행되기 때문에 중복되는 url을 작성할 경우
# 작은 범위의 경로를 상단에 작성하는 것이 좋음
@app.get("/teachers/me")
async def get_teacher():
    return {"message" : "곰 강사입니다."}

@app.get("/teachers/{teachers_type}")
async def get_teacher(teachers_type:Teacher):
    if teachers_type is Teacher.bear:
        return {"message" : "곰 강사입니다."}
    else:
        return {"message" : "고릴라 강사입니다."}
