from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, StringConstraints

app = FastAPI(title="2단계 - 요청 검증")


class TaskCreate(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


@app.get("/tasks/{task_id}")
def inspect_task(
    task_id: Annotated[int, Path(gt=0)],
    verbose: bool = False,
) -> dict[str, int | bool]:
    return {"task_id": task_id, "verbose": verbose}


@app.get("/tasks")
def inspect_list(
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> dict[str, int]:
    return {"limit": limit}


# 검증과 공백 제거가 끝난 모델을 그대로 반환해 변환 결과를 확인한다.
@app.post("/tasks")
def inspect_body(task: TaskCreate) -> TaskCreate:
    return task
