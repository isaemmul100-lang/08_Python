from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"안녕하세요"}


@app.get("/items")
async def read_items(request: Request):
    # Request에서 확인 가능한 내용
    # body() : 본문 꺼내기 가능
    # headers : 헤더 꺼내기 가능
    host = request.client.host # 클라이언트의 ip
    content_type = request.headers.get("Content-Type") # content-type는 body에 있는 

    return {"clienthost": host, "Content-Type": content_type}

@app.post("/items")
async def read_items(request: Request):
    # Request에서 확인 가능한 내용
    # body() : 본문 꺼내기 가능
    # headers : 헤더 꺼내기 가능
    host = request.client.host # 클라이언트의 ip
    content_type = request.headers.get("Content-Type") # content-type는 body에 있는 
    body = await request.body() # bytes로 본문을 반환하기 때문에 응답에 담기 위해서는 await 필요

    return {"Clienthost": host, "Content-Type": content_type, "Body": body.decode("utf-8")}

# RequestBody - 클래스타입으로 BaseModel을 상속받아 구현
class Teacher(BaseModel):
    is_working: bool
    name: str
    nickname: str | None = None # 선택(Optional)

@app.post("/teachers")
async def teacher_info(teacher: Teacher):
    if teacher.nickname:
        return f"안녕하세요 닉네임은 {teacher.nickname}이고 현재 일하는 상태는 {teacher.is_working} 이며, 이름은 {teacher.name}입니다."

    return f"안녕하세요 현재 일하는 상태는 {teacher.is_working} 이며, 이름은 {teacher.name}입니다."

# 경로매개변수(path-parameter)  : url에 선언을 한다.
# HTTPBody영역(requestBody)    : 클래스 타입의 매개변수
# 쿼리매개변수(query-parameter) : 그 외

### 연습문제
# (int)student_no : path_parameter로 받고
# Student : requestbody (이름(str), 나이(int))
# (str)lecture_name : query_parameter로 받고

# student_no, name, age, lecture_name을 출력
# ?
class Student(BaseModel):
    name: str
    age: int

@app.post("/students/{student_no}")
async def root(student_no:int, Student:Student, lecture_name:str):
    return f"{student_no} {Student.name} {Student.age} {lecture_name}"