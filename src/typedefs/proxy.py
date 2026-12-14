from __future__ import annotations
from typing import TypedDict, Literal


class Proxy(TypedDict):
    proxy_type: Literal['socks5']
    addr: str
    port: int
    username: str | None
    password: str | None