from __future__ import annotations
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

from typedefs import Id, Username, IdOrUsername
from enums import SupportedIntegrations


T = TypeVar('T', bound=Id | Username)


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestIdBase(RequestBase, Generic[T]):
    id: T


RequestId = RequestIdBase[Id]
RequestUsername = RequestIdBase[Username]

class RequestIdUnion(RequestBase):
    id: IdOrUsername = Field(alias='id-or-username')

class RequestGetEntity(RequestIdUnion):
    integration: SupportedIntegrations
    return_raw: bool = Field(alias='return-raw')