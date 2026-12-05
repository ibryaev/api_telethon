from __future__ import annotations
from typing import TYPE_CHECKING, Any, overload
from datetime import datetime, date

if TYPE_CHECKING:
    from typedefs import UserIdUnion


def clear_uid(uid: UserIdUnion) -> UserIdUnion:
    """
    Clears the *username* from '@' and '-100'.

    :return UserId: If after all *username* is digit.
    :return UserUsername: If after all *username* is still string.
    """
    uid = str(uid)
    uid = uid.removeprefix('@')#.lower()
    uid = uid.removeprefix('-100')
    return int(uid) if uid.isdigit() else uid

@overload
def clear_dict(value: dict[str, Any]) -> dict[str, Any]: ...

@overload
def clear_dict(value: list[Any] | tuple[Any, ...]) -> list[Any]: ...

@overload
def clear_dict(value: datetime | date | bytes) -> str: ...

def clear_dict(value: dict[str, Any] | list[Any] | tuple[Any] | datetime | date | bytes) -> dict[str, Any] | list[Any] | str:
    """
    Рекурсивно обходит словарь/список, выкидывает служебные ключи '_'
    и приводит значения к JSON-совместимым типам.
    """
    if isinstance(value, dict):
        return {k: clear_dict(v) for k, v in value.items() if k != '_'}

    if isinstance(value, (list, tuple)):
        return [clear_dict(item) for item in value]

    if isinstance(value, (datetime, date)):
        return value.isoformat()

    if isinstance(value, bytes):
        return value.hex()

    return value