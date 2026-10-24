from __future__ import annotations
from uvicorn import run
from contextlib import asynccontextmanager

from fastapi import FastAPI

from config import (
    th,
    API_DOMAIN, API_PORT, API_ROOT_PATH
)
from api import router
from singleton import set_th


@asynccontextmanager
async def lifespan(app: FastAPI):
    set_th(th)
    await th.start()
    yield
    await th.disconnect()


app = FastAPI(
    title='api_telethon',
    description='https://codeberg.org/ourempirecommunity/api_telethon',
    lifespan=lifespan,
    root_path=API_ROOT_PATH
)
app.include_router(router)


if __name__ == '__main__':
    run(
        app='main:app',
        host=API_DOMAIN,
        port=API_PORT,
        reload=True
    )