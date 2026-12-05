from __future__ import annotations
from typing import TypedDict


class Proxy(TypedDict):
    proxy_type: str
    addr: str
    port: int
    username: str | None
    password: str | None