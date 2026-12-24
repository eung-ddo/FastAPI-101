from collections.abc import Sequence
from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query, Response, status
from sqlmodel import Session, select

from .database import SessionDep
from .models import Task, TaskCreate, TaskRead, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])

TaskId = Annotated[int, Path(gt=0)]


def require_task(session: Session, task_id: int) -> Task:
    task = session.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="할 일을 찾을 수 없습니다.")
    return task


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, session: SessionDep) -> Task:
    task = Task(title=payload.title)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.get("", response_model=list[TaskRead])
def list_tasks(
    session: SessionDep,
    completed: bool | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> Sequence[Task]:
    statement = select(Task).order_by(Task.id).limit(limit)
    if completed is not None:
        statement = statement.where(Task.completed == completed)
    return session.exec(statement).all()


@router.get("/{task_id}", response_model=TaskRead)
def read_task(task_id: TaskId, session: SessionDep) -> Task:
    return require_task(session, task_id)


@router.patch("/{task_id}", response_model=TaskRead)
def update_task(task_id: TaskId, payload: TaskUpdate, session: SessionDep) -> Task:
    task = require_task(session, task_id)
    task.completed = payload.completed
    session.commit()
    session.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: TaskId, session: SessionDep) -> Response:
    task = require_task(session, task_id)
    session.delete(task)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
