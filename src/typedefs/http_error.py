from __future__ import annotations
from typing import TypedDict


class _HttpErrorInner(TypedDict):
    code: int
    message: str

class HttpError(TypedDict):
    error: _HttpErrorInner