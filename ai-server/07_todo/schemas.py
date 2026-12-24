from pydantic import BaseModel, Field

# 저장하고 응답할 Todo 모델
class Todo(BaseModel):
    id: int
    task: str
    completed: bool = False

# 수정 요청에서 받을 Body 형태의 모델
class TodoUpdate(BaseModel):
    task: str | None = Field(default=None, min_length=1, max_length=200)
    completed: bool | None = None

class TodoCreate(BaseModel):
    task: str = Field(default=None, min_length=1, max_length=200)
    completed: bool | None = False