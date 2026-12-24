# 5단계 · API 테스트

서버 실행 없이 저장소 루트에서 테스트를 바로 실행할 수 있습니다.

```bash
uv run python -m pytest
uv run python -m pytest -k invalid_title -v
```

[테스트 코드](../../tests/test_tasks.py)에서 `TestClient`는 4단계 앱에 HTTP 요청을 보냅니다. `with TestClient(...)` 블록은 앱을 시작하고 종료해 `lifespan`을 실행합니다. `tmp_path`로 테스트마다 임시 DB 파일을 만들기 때문에 각 테스트는 빈 DB에서 시작합니다.

- `test_task_lifecycle`은 생성 → 조회 → 완료 처리 → 삭제를 검증합니다.
- `test_invalid_title`은 제목 세 가지를 각각 요청해 `422`와 오류 위치를 확인합니다.
- `test_list_is_ordered_and_limited`는 ID 순서와 `limit`을 검증합니다.
- `test_data_survives_restart`는 첫 앱을 종료하고 같은 DB 파일을 쓰는 새 앱에서 데이터를 조회합니다.

## 직접 해보기

존재하지 않는 ID를 수정하는 테스트를 추가하세요. `client.patch("/tasks/999", json={"completed": True})`의 응답 상태가 `404`인지 확인해 보세요.

[FastAPI 공식 문서 · 테스트](https://fastapi.tiangolo.com/tutorial/testing/)
