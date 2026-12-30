from __future__ import annotations
from typing import TYPE_CHECKING
from uvicorn import run
from contextlib import asynccontextmanager

if TYPE_CHECKING:
    from typedefs import Proxy

from fastapi import FastAPI
from dotenv import load_dotenv

from config import (
    TELEGRAM_API_ID, TELEGRAM_API_HASH,
    PROXY_ADDRESS, PROXY_PORT, PROXY_USERNAME, PROXY_PASSWORD,
    API_ADDRESS, API_PORT, API_ROOT_PATH, API_VERSION,
    API_TITLE, API_DESCRIPTION, API_GIT_REMOTE_URL
)
from telethon_handlers import TelethonHandlers
from api import router
from singleton import set_th


@asynccontextmanager
async def lifespan(app: FastAPI):
    proxy: Proxy | None = None
    if PROXY_ADDRESS and PROXY_PORT:
        proxy = { # type: ignore[assignment] # proxy IS a dict[str, str | int]
            'proxy_type': 'socks5',
            'addr': PROXY_ADDRESS,
            'port': PROXY_PORT
        }
        if PROXY_USERNAME: proxy['username'] = PROXY_USERNAME # type: ignore[index] # proxy IS a dict[str, str | int]
        if PROXY_PASSWORD: proxy['password'] = PROXY_PASSWORD # type: ignore[index] # proxy IS a dict[str, str | int]

    th = TelethonHandlers(
        api_id=TELEGRAM_API_ID,
        api_hash=TELEGRAM_API_HASH,
        proxy=proxy
    )
    set_th(th)

    load_dotenv()
    await th.start()
    yield
    await th.disconnect()


app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION + ' ' + API_GIT_REMOTE_URL,
    lifespan=lifespan,
    root_path=API_ROOT_PATH,
    version=API_VERSION
)
app.include_router(router)


if __name__ == '__main__':
    run(
        app='main:app',
        host=API_ADDRESS,
        port=API_PORT,
        reload=True
    )