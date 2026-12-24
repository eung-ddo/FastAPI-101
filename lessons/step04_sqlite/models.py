from typing import Annotated

from pydantic import BaseModel, StringConstraints
from sqlmodel import Field, SQLModel


class Task(SQLModel, table=True):
    __table_args__ = {"sqlite_autoincrement": True}

    # INSERT 전에는 None이고, DB가 저장할 때 ID를 부여한다.
    id: int | None = Field(default=None, primary_key=True)
    title: str
    completed: bool = False


class TaskCreate(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class TaskUpdate(BaseModel):
    completed: bool


class TaskRead(TaskCreate):
    id: int
    completed: bool
