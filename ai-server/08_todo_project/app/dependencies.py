# 의존성 주입을 위한 저장소
# 라우터에는 TodoService를 연결, 서비스에는 TodoRepository

from fastapi import Depends
from typing import Annotated

from app.service.todo_service import TodoService
from app.repositories.todo_repository import TodoRepository

# Todo 목록을 가지고 있는 객체
todo_repository = TodoRepository()

# FastAPI가 저장소가 필요할 때 호출하는 함수
def get_todo_repository() -> TodoRepository:
    return todo_repository

# Annotated를 이용해서 FastAPI가 읽을 정보를 추가
# Depends : 해당 함수를 호출해 반환값을 repository에 넣으라는 뜻
def get_todo_service(
        repository:Annotated[TodoRepository, Depends(get_todo_repository)]
        ) -> TodoService:
    return TodoService(repository)

# 라우터에 등록
# Annotated : 타입에 추가 정보를 붙이는 문법
TodoServiceDep = Annotated[TodoService, Depends(get_todo_service)]