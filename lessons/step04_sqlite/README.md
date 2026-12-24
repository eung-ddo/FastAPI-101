# 4단계 · SQLite CRUD

```bash
uv run uvicorn lessons.step04_sqlite.main:app --reload
```

3단계에서 사용한 URL과 JSON으로 SQLite에 저장하고 조회할 수 있습니다. 서버를 저장소 루트에서 시작하면 `tasks.db` 파일이 생성됩니다.

| 파일 | 역할 |
| --- | --- |
| [main.py](main.py) | 앱을 만들고 시작 시 엔진과 테이블을 준비합니다. |
| [router.py](router.py) | API 경로와 각 경로의 조회·저장 로직을 정의합니다. |
| [database.py](database.py) | `Depends`로 요청마다 세션을 열고 종료 시 닫습니다. |
| [models.py](models.py) | SQLite 테이블 모델과 요청·응답 모델을 정의합니다. |

`POST /tasks`의 흐름을 따라가 보세요. `TaskCreate`가 본문을 검증하고, `get_session`이 요청의 DB 세션을 제공합니다. 라우터는 `Task`를 세션에 추가하고 `commit()`으로 저장합니다. `refresh()`는 DB에서 부여한 ID를 포함해 저장된 값을 읽어 오고, `response_model`이 `TaskRead` 형식으로 응답합니다.

```bash
curl -i http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"SQLite 저장 확인"}'
```

서버를 껐다가 같은 명령과 작업 디렉터리로 다시 시작하고, 다음 요청에서 같은 할 일이 조회되는지 확인하세요.

```bash
curl -i http://127.0.0.1:8000/tasks
```

## 직접 해보기

완료·미완료 할 일을 각각 하나씩 만든 뒤 `GET /tasks?completed=false&limit=1`을 보내세요. [router.py](router.py)의 `where`, `order_by`, `limit`이 각각 조회 결과에 어떤 영향을 주는지 확인하세요.

[FastAPI 공식 문서 · 관계형 데이터베이스](https://fastapi.tiangolo.com/tutorial/sql-databases/)
