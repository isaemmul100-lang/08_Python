from fastapi import APIRouter, status
from app.dependencies import TodoServiceDep
from app.schemas.todo import TodoResponse, TodoCreateRequest, TodoUpdateRequest

# Controller
router = APIRouter(prefix="/todo", tags=["todos"])

# 전체조회 - 조건 : completed: bool | None = None
# Todo를 전달 -> TodoResponse로 변경되어 응답됨
@router.get("", response_model=list[TodoResponse])
async def find_all_todos(service: TodoServiceDep, completed: bool | None = None):
    return service.get_todos(completed)

# Todo 단건조회
@router.get("/todos/{todo_id}", response_model=TodoResponse)
async def get_todo(service: TodoServiceDep, todo_id: int):
    return service.get_todo(todo_id)

# Todo 등록
@router.post("/todos", status_code=status.HTTP_201_CREATED, response_model=TodoResponse)
async def create_todo(service: TodoServiceDep, request: TodoCreateRequest):
    return service.create_todo(request)

# Todo 수정
@router.patch("/todos/{todo_id}", status_code=status.HTTP_200_OK, response_model=TodoResponse)
async def update_todo(service: TodoServiceDep, todo_id: int, request: TodoUpdateRequest):
    return service.update(todo_id, request)

# Todo 삭제
@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(service: TodoServiceDep, todo_id: int):
    return service.delete_todo(todo_id)