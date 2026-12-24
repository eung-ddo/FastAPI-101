from itertools import count
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, Response, status
from pydantic import BaseModel, StringConstraints

app = FastAPI(title="3단계 - 메모리 CRUD")

TaskId = Annotated[int, Path(gt=0)]


class TaskCreate(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class TaskUpdate(BaseModel):
    completed: bool


class TaskRead(TaskCreate):
    id: int
    completed: bool


tasks: dict[int, TaskRead] = {}
task_ids = count(start=1)


def require_task(task_id: int) -> TaskRead:
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="할 일을 찾을 수 없습니다.")
    return task


# 메모리 조작만 하므로 각 핸들러는 await 없이 끝난다.
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate) -> TaskRead:
    task = TaskRead(id=next(task_ids), title=payload.title, completed=False)
    tasks[task.id] = task
    return task


@app.get("/tasks")
async def list_tasks(
    completed: bool | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[TaskRead]:
    matching_tasks = [
        task for task in tasks.values()
        if completed is None or task.completed == completed
    ]
    return matching_tasks[:limit]


@app.get("/tasks/{task_id}")
async def read_task(task_id: TaskId) -> TaskRead:
    return require_task(task_id)


@app.patch("/tasks/{task_id}")
async def update_task(task_id: TaskId, payload: TaskUpdate) -> TaskRead:
    task = require_task(task_id)
    task.completed = payload.completed
    return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: TaskId) -> Response:
    require_task(task_id)
    del tasks[task_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
