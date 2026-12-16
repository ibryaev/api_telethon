from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from typedefs import UserIdUnion, ChatIdUnion
from enums import SupportedIntegrations


class RequestBase(BaseModel):
    model_config = ConfigDict(frozen=True)

class RequestID(RequestBase):
    id: UserIdUnion | ChatIdUnion = Field(alias='id-or-username')

class RequestGetEntity(RequestID):
    integration: SupportedIntegrations
    return_raw: bool