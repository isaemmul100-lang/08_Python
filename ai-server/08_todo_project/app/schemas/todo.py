from pydantic import BaseModel, Field

# 응답
class TodoResponse(BaseModel):
    id: int
    task: str
    completed: bool

class TodoCreateRequest(BaseModel):
    task: str
    completed: bool | None = False

class TodoUpdateRequest(BaseModel):
    task: str
    completed: bool | None = None