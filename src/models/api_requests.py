from __future__ import annotations
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from typedefs import UserIdUnion


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestUID(RequestBase):
    uid: UserIdUnion = Field(alias='user-id-or-username')

class RequestGetUser(RequestUID):
    return_type: Literal['telethon', 'aiogram']
    return_raw: bool