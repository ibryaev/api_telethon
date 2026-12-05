from __future__ import annotations
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from typedefs import UserIdUnion, ChatIdUnion


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestID(RequestBase):
    id: UserIdUnion | ChatIdUnion = Field(alias='id-or-username')

class RequestGetUser(RequestID):
    return_type: Literal['telethon', 'aiogram']
    return_raw: bool