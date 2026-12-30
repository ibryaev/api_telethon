from __future__ import annotations
from typing import Any, Generic, TypedDict, TypeVar


T = TypeVar("T")


class DictPing(TypedDict):
    title: str
    description: str
    git_remote_url: str
    version: str

class Result(TypedDict, Generic[T]):
    version: str
    result: T

# ResultBool = Result[bool]
ResultInt = Result[int]
ResultStr = Result[str]
ResultDict = Result[dict[str, Any]]
ResultListStr = Result[list[str]]
ResultDictPing = Result[DictPing]
ResultNone = Result[None]