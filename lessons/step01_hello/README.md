# 1단계 · 첫 API

```bash
uv run uvicorn lessons.step01_hello.main:app --reload
```

`main:app`은 [main.py](main.py)에 선언한 `app` 객체를 가리킵니다. `@app.get("/health")`는 HTTP 메서드와 URL 경로를 함수에 연결합니다. 함수가 반환한 딕셔너리는 JSON으로 전송됩니다.

```bash
curl -i http://127.0.0.1:8000/health
```

응답 상태는 `200 OK`, 본문은 `{"status":"ok"}`입니다. `curl -i`는 본문과 함께 상태 줄과 헤더도 보여 줍니다.

## 직접 해보기

`GET /hello`를 추가하고 `{"message":"안녕하세요"}`를 반환하세요. [Swagger UI](http://127.0.0.1:8000/docs)에서 새 경로가 표시되는지 확인하세요.

[FastAPI 공식 문서 · 첫걸음](https://fastapi.tiangolo.com/tutorial/first-steps/)
