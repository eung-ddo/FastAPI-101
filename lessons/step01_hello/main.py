from fastapi import FastAPI

app = FastAPI(title="1단계 - 첫 API")


# GET /health 요청과 이 함수를 연결한다.
@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
