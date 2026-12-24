from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel, create_engine

from .router import router


def create_app(database_url: str = "sqlite:///./tasks.db") -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_engine(
            database_url,
            connect_args={"check_same_thread": False},
        )
        try:
            SQLModel.metadata.create_all(engine)
            app.state.engine = engine
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="4단계 - SQLite CRUD", lifespan=lifespan)
    app.include_router(router)
    return app


app = create_app()
