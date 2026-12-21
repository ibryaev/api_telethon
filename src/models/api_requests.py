from __future__ import annotations
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

from typedefs import (
    UserId, ChatId,
    UserUsername, ChatUsername,
    UserIdUnion, ChatIdUnion
)
from enums import SupportedIntegrations


T = TypeVar(
    'T',
    bound=UserId | ChatId | UserUsername | ChatUsername
)


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestIdBase(RequestBase, Generic[T]):
    id: T


RequestId = RequestIdBase[UserId | ChatId]
RequestUsername = RequestIdBase[UserUsername | ChatUsername]

class RequestIdUnion(RequestBase):
    id: UserIdUnion | ChatIdUnion = Field(alias='id-or-username')

class RequestGetEntity(RequestIdUnion):
    integration: SupportedIntegrations
    return_raw: bool = Field(alias='return-raw')