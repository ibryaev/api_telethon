from __future__ import annotations
from typing import TypedDict

from typedefs import UserUsername


class ResultUsernames(TypedDict):
    result: list[UserUsername]