from __future__ import annotations
from typing import TypedDict


class ResultAiogramUser(TypedDict):
    id: int
    is_bot: bool
    first_name: str
    last_name: str | None
    username: str | None
    language_code: str | None
    is_premium: bool | None