from app.models.todo import Todo
from app.schemas.todo import TodoCreateRequest, TodoUpdateRequest
from itertools import count

class TodoRepository:
    def __init__(self) -> None:
        self.todos: list[Todo] = [
        Todo(id=1, task="FastAPI 프로젝트 실행하기"),
        Todo(id=2, task="Todo API 목록 만들기 실습", completed=True),
        ]
        self.next_id = count(3)

    # 전체조회
    def find_all(self, completed: bool | None = None) -> list[Todo]:
        result = self.todos[::-1]

        if completed is not None:
            result = [todo for todo in result if todo.completed == completed]

        return result

    # 단건조회
    def find_by_id(self, todo_id: int) -> Todo | None:
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    # todo 생성
    def create_todo(self, request: TodoCreateRequest) -> Todo | None:
        todo = Todo(
            id=next(self.next_id),
            task=request.task,
            completed=request.completed
        )
        self.todos.append(todo)
        return todo

    # todo 수정
    def update_todo(self, todo: TodoUpdateRequest, request: TodoUpdateRequest) -> Todo | None:
        todo.task = request.task
        todo.completed = request.completed or False

        return todo

    # todo 삭제
    def delete_todo(self, todo: Todo):
        self.todos.remove(todo)