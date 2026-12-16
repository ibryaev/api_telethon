from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import UserIdUnion, ChatIdUnion

from enums import EntityType


class ApiTelethonBaseError(Exception):
    def __init__(self, status_code: int, detail: str) -> None:
        self.status_code = status_code
        self.detail = detail

        super().__init__(f'Error {self.status_code} - {self.detail}')

class ApiTelethonUnexpectedError(ApiTelethonBaseError):
    def __init__(self):
        super().__init__(500, 'An unexpected error has occured')

class ApiTelethonNotFoundError(ApiTelethonBaseError):
    def __init__(self, id: UserIdUnion | ChatIdUnion, entity_type: EntityType = EntityType.NOT_SPECIFIED) -> None:
        super().__init__(
            status_code=404,
            detail=f'{entity_type} with ID or username \'{id}\' not found or private. If it\'s private, try to provide username instead of ID'
        )

class ApiTelethonInvalidIDError(ApiTelethonBaseError):
    def __init__(self) -> None:
        super().__init__(
            status_code=400,
            detail='Invalid Telegram ID'
        )

class ApiTelethonExpectationError(ApiTelethonBaseError):
    def __init__(self, id: UserIdUnion | ChatIdUnion, entity_type: EntityType = EntityType.NOT_SPECIFIED):
        super().__init__(
            status_code=417,
            detail=f'\'{id}\' isn\'t related with {entity_type.lower()}'
        )