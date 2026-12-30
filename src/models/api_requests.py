# If a param contains an underscore in their name,
# it is important to add a Field.alias, wich will
# replace it with a hyphen.
# E.g.:
# id_or_username: int | str = Field(alias='id-or-username')

from __future__ import annotations
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

from typedefs import Id, Username, IdOrUsername
from enums import SupportedIntegrations


T = TypeVar('T', bound=Id | Username)


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestGetEntityBase(RequestBase):
    integration: SupportedIntegrations
    return_raw: bool = Field(alias='return-raw')

class RequestIdBase(RequestBase, Generic[T]):
    id: T


RequestId = RequestIdBase[Id]
RequestUsername = RequestIdBase[Username]
RequestIdUnion = RequestIdBase[IdOrUsername]

class RequestGetUserOrChat(RequestIdUnion, RequestGetEntityBase):
    pass