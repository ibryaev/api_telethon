from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import UserIdUnion

from enums import EntityType


class ApiTelethonBaseError(Exception):
    pass

class ApiTelethonUnexpectedError(ApiTelethonBaseError):
    pass

class   ApiTelethonNotFoundError(ApiTelethonBaseError):
    def __init__(self, uid: UserIdUnion, entity_type: EntityType = EntityType.NOT_SPECIFIED) -> None:
        super().__init__(f'{entity_type} with ID or username \'{uid}\' not found or private. If it\'s private, try to provide username instead of ID')

class ApiTelethonInvalidIDError(ApiTelethonBaseError):
    def __init__(self) -> None:
        super().__init__('Invalid Telegram ID')