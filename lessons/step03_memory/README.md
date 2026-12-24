# 3단계 · 메모리 CRUD

```bash
uv run uvicorn lessons.step03_memory.main:app --reload
```

[main.py](main.py)의 `tasks` 딕셔너리는 ID로 할 일을 찾습니다. `TaskCreate`는 생성할 때 받는 제목, `TaskUpdate`는 수정할 완료 상태, `TaskRead`는 응답에 들어갈 제목·ID·완료 상태를 정의합니다. 목록은 생성 순서대로 반환하며 `completed` 필터와 `limit`을 적용할 수 있습니다.

| 메서드와 경로 | 동작 | 성공 상태 |
| --- | --- | --- |
| `POST /tasks` | `{"title":"FastAPI 공부"}`로 생성 | `201 Created` |
| `GET /tasks` | 목록 조회 | `200 OK` |
| `GET /tasks/{task_id}` | ID로 조회 | `200 OK` |
| `PATCH /tasks/{task_id}` | `{"completed":true}`로 완료 상태 수정 | `200 OK` |
| `DELETE /tasks/{task_id}` | ID로 삭제 | `204 No Content` |

처음 실행한 서버에서 다음 요청을 순서대로 보내 보세요. 이미 데이터를 만들었다면 생성 응답의 ID를 후속 요청에 넣으세요.

```bash
curl -i http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"FastAPI 공부"}'

curl -i -X PATCH http://127.0.0.1:8000/tasks/1 \
  -H 'Content-Type: application/json' \
  -d '{"completed":true}'

curl -i 'http://127.0.0.1:8000/tasks?completed=true'

curl -i -X DELETE http://127.0.0.1:8000/tasks/1

curl -i http://127.0.0.1:8000/tasks/1
```

마지막 요청은 `404`를 반환합니다. `/tasks/0`을 요청하면 ID 조건에 걸려 `422`를 반환합니다. 딕셔너리는 서버 프로세스의 메모리에 있으므로 재시작하면 목록이 비워집니다.

## 직접 해보기

할 일을 하나 만들어 서버를 종료하고, 다시 실행한 뒤 `GET /tasks`가 빈 배열을 반환하는지 확인하세요. 그다음 목록에 `offset` 쿼리 매개변수를 추가하고 두 건을 만들어 `offset=1&limit=1`로 두 번째 항목을 조회해 보세요.

[FastAPI 공식 문서 · 오류 처리](https://fastapi.tiangolo.com/tutorial/handling-errors/)
