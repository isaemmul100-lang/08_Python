from app.repositories.todo_repository import TodoRepository
from app.models.todo import Todo
from app.core import exceptions
from app.schemas.todo import TodoCreateRequest, TodoUpdateRequest

# 비즈니스 로직을 담당
class TodoService:
    # 의존성 주입
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    # 응답이 list[Todo]
    def get_todos(self, completed: bool | None = None) -> list[Todo]:
        return self.repository.find_all(completed)

    # 단건조회
    def get_todo(self, todo_id: int) -> Todo:
        todo = self.repository.find_by_id(todo_id)

        # 없으면 에러
        if todo is None:
            raise exceptions.TodoNotFoundError(todo_id)
        
        return todo

    # todo 생성
    def create_todo(self, request: TodoCreateRequest) -> Todo:
        if not request.task or not request.task.strip():
            raise exceptions.EmptyTaskError()
        
        todo = self.repository.create_todo(request)

        return todo

    # todo 수정
    def update(self, todo_id: int, request: TodoUpdateRequest) -> Todo:
        if not request.task or not request.task.strip():
            raise exceptions.EmptyTaskError()
        
        todo = self.repository.find_by_id(todo_id)
        
        if todo is None:
            raise exceptions.TodoNotFoundError(todo_id)

        update_todo = self.repository.update_todo(todo, request)

        return update_todo

    # todo 삭제
    def delete_todo(self, todo_id: int):
        todo = self.repository.find_by_id(todo_id)
        if todo is None:
            raise exceptions.TodoNotFoundError(todo_id)
        
        self.repository.delete_todo(todo)