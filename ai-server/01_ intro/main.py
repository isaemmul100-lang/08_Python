from fastapi import FastAPI

# uv init --python 3.14 : uv 프로젝트 생성
# uv sync : pyproject.toml 파일에 작성된 내용을 반영 -> .venv : 가상환경

# uv add : 의존성 추가(라이브러리 설치)
# uv add fastapi[standard] : fastapi와 관련있는(많이 사용되는) 라이브러리들을 함께 설치 (uvicorn 등등)

app = FastAPI()

# 실행시킬 때:
# 1. main.py 경로로 이동
# 2. uv run fastapi dev main.py : fastapi dev를 추가하면 파일 변화가 생겼을 때 자동으로 재시작해줌

@app.get("/") # pathparameter : 경로 변수 / queryparameter : ?name=bear / requestbody 영역
async def root():
    return {"message":"안녕하세요"}