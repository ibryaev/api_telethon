from __future__ import annotations
from asyncio import run

from telethon_handlers import TelethonHandlers

from config import (
    TG_API_ID, TG_API_HASH,
    PROXY_ADDR, PROXY_PORT, PROXY_USERNAME, PROXY_PASSWORD
)
from singleton import set_th


_proxy: dict | None = None
if PROXY_ADDR and PROXY_PORT:
    _proxy = {
        'proxy_type': 'socks5',
        'addr': PROXY_ADDR,
        'port': PROXY_PORT,
        'username': PROXY_USERNAME,
        'password': PROXY_PASSWORD
    }


async def main() -> None:
    th = TelethonHandlers(
        api_id=TG_API_ID,
        api_hash=TG_API_HASH,
        proxy=_proxy
    )
    set_th(th)

    await th.client.start()

if __name__ == "__main__":
    run(main())