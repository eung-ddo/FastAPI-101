import pytest
from fastapi.testclient import TestClient

from lessons.step04_sqlite.main import create_app


@pytest.fixture
def client(tmp_path):
    # 테스트마다 별도 DB 파일을 사용한다. with 블록이 lifespan을 실행한다.
    app = create_app(f"sqlite:///{tmp_path / 'test.db'}")
    with TestClient(app) as test_client:
        yield test_client


def test_task_lifecycle(client):
    created = client.post("/tasks", json={"title": "  FastAPI 공부  "})

    assert created.status_code == 201
    task = created.json()
    task_id = task["id"]
    assert task == {"id": task_id, "title": "FastAPI 공부", "completed": False}
    assert client.get(f"/tasks/{task_id}").json() == task
    assert client.get("/tasks?completed=false").json() == [task]

    updated = client.patch(f"/tasks/{task_id}", json={"completed": True})

    assert updated.status_code == 200
    completed_task = {**task, "completed": True}
    assert updated.json() == completed_task
    assert client.get("/tasks?completed=true").json() == [completed_task]
    assert client.get("/tasks?completed=false").json() == []

    deleted = client.delete(f"/tasks/{task_id}")

    assert deleted.status_code == 204
    assert deleted.content == b""
    assert client.get(f"/tasks/{task_id}").status_code == 404


@pytest.mark.parametrize("title", ["", "   ", "a" * 101])
def test_invalid_title(client, title):
    response = client.post("/tasks", json={"title": title})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "title"]
    assert client.get("/tasks").json() == []


def test_list_is_ordered_and_limited(client):
    for title in ("첫 번째", "두 번째"):
        assert client.post("/tasks", json={"title": title}).status_code == 201

    response = client.get("/tasks?limit=1")

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["첫 번째"]
    assert client.get("/tasks?limit=0").status_code == 422


def test_data_survives_restart(tmp_path):
    database_url = f"sqlite:///{tmp_path / 'restart.db'}"

    with TestClient(create_app(database_url)) as first_client:
        created = first_client.post("/tasks", json={"title": "재시작 실습"})
        assert created.status_code == 201
        task = created.json()

    with TestClient(create_app(database_url)) as restarted_client:
        response = restarted_client.get(f"/tasks/{task['id']}")

    assert response.status_code == 200
    assert response.json() == task
