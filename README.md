# FastAPI 백엔드 실습

할 일 API 하나를 조금씩 확장하면서 HTTP 요청이 Python 함수, 입력 검증, 데이터베이스로 이어지는 과정을 공부합니다. 1~4단계는 각각 바로 실행할 수 있습니다. 5단계에서는 4단계 API를 테스트합니다.

## 시작하기

터미널에서 저장소 루트로 이동한 뒤, [uv](https://docs.astral.sh/uv/getting-started/installation/)로 Python 환경과 패키지를 준비합니다.

```bash
uv sync --python 3.12 --locked
uv run uvicorn lessons.step01_hello.main:app --reload
```

서버가 켜지면 [Swagger UI](http://127.0.0.1:8000/docs)에서 API를 선택하고 **Try it out → Execute**를 눌러 보세요. 브라우저에서 [첫 응답](http://127.0.0.1:8000/health)을 바로 확인할 수도 있습니다. 다음 단계로 넘어갈 때는 터미널에서 `Ctrl+C`로 서버를 종료하고 해당 단계의 명령을 실행하세요.

## 학습 순서

| 단계 | 배울 내용 | 먼저 읽을 코드 |
| --- | --- | --- |
| [1. 첫 API](lessons/step01_hello/README.md) | 앱 생성, 라우트, JSON 응답 | [main.py](lessons/step01_hello/main.py) |
| [2. 요청 검증](lessons/step02_validation/README.md) | 경로·쿼리·본문, Pydantic, 422 | [main.py](lessons/step02_validation/main.py) |
| [3. 메모리 CRUD](lessons/step03_memory/README.md) | 생성·조회·수정·삭제, 상태 코드 | [main.py](lessons/step03_memory/main.py) |
| [4. SQLite CRUD](lessons/step04_sqlite/README.md) | 라우터 분리, 세션 주입, 영속 저장 | [router.py](lessons/step04_sqlite/router.py) |
| [5. API 테스트](lessons/step05_testing/README.md) | pytest, TestClient, 테스트용 DB | [test_tasks.py](tests/test_tasks.py) |

각 단계에서 코드를 읽고 응답을 먼저 예상해 보세요. 요청을 보내 예상과 비교한 뒤, 실습 과제에서 코드를 한 곳만 바꾸고 같은 요청을 다시 보내 보세요.
