# 2단계 · 요청 검증

```bash
uv run uvicorn lessons.step02_validation.main:app --reload
```

[main.py](main.py)에서 `task_id`는 URL 경로에서, `verbose`와 `limit`은 물음표 뒤의 쿼리 문자열에서 들어옵니다. `TaskCreate`는 JSON 본문의 구조와 제목 길이를 정의합니다. 이 단계의 함수들은 검증과 변환을 거친 값을 응답으로 보여 줍니다.

| 직접 보낼 요청 | 예상 |
| --- | --- |
| `GET /tasks/7?verbose=true` | `200`, `{"task_id":7,"verbose":true}` |
| `GET /tasks/0` | `422`, 오류 위치 `["path","task_id"]` |
| `GET /tasks?limit=0` | `422`, 오류 위치 `["query","limit"]` |
| `POST /tasks`에 `{"title":"  책 읽기  "}` | `200`, `{"title":"책 읽기"}` |
| `POST /tasks`에 `{"title":"   "}` | `422`, 오류 위치 `["body","title"]` |

```bash
curl -i http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"  책 읽기  "}'
```

## 직접 해보기

`limit`의 최댓값을 10으로 바꾸고 기본값도 범위 안으로 조정하세요. 값 생략, `limit=10`, `limit=11` 순서로 요청해 `200`, `200`, `422`를 확인하세요.

[FastAPI 공식 문서 · 요청 본문](https://fastapi.tiangolo.com/tutorial/body/)
