from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# 우리 서비스만의 예외
class AppError(Exception):
    status_code = 400
    code = "BAD_REQUEST"

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class TodoNotFoundError(AppError):
    # 오버라이딩
    status_code = 404
    code = "TODO_NOT_FOUND"

    def __init__(self, todo_id: str):
        super().__init__(f"{todo_id}번 Todo를 찾을 수 없습니다.")

class EmptyTaskError(AppError):
    status_code = 400
    code = "EMPTY_TASK"

    def __init__(self):
            super().__init__("할 일 내용을 입력해 주세요.")

# 공통 예외처리(Spring의 ControllerAdvice 같은 역할)
# AppError를 상속한 예외가 발생하면 같은 형식으로 처리할 수 있다.

def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, error: AppError):
        return JSONResponse(
            status_code=error.status_code,
            content={"code": error.code, "message": error.message}
        )