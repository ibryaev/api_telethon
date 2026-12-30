from __future__ import annotations
from typing import TYPE_CHECKING, Any, overload
from datetime import datetime, date

if TYPE_CHECKING:
    from telethon.types import User, Channel # type: ignore[import-untyped]
    from typedefs import (
        Username,
        ChatId
    )


def clear_username(username: Username) -> Username:
    """
    Clears the *username* from '@'.
    """
    return username.removeprefix('@')#.lower()

def shifted_cid(cid: ChatId) -> ChatId:
    """
    Source: :meth:`aiogram.types.Chat.shifted_id`.

    Returns shifted chat ID (positive and without "-100" prefix).
    Mostly used for private links like t.me/c/chat_id/message_id

    Currently supergroup/channel IDs have 10-digit ID after "-100" prefix removed.
    However, these IDs might become 11-digit in future. So, first we remove "-100"
    prefix and count remaining number length. Then we multiple
    -1 * 10 ^ (number_length + 2)
    Finally, self.id is substracted from that number
    """
    short_id = str(cid).replace("-100", "")
    shift = int(-1 * pow(10, len(short_id) + 2))
    return shift - cid

def extract_username(entity: User | Channel) -> Username | None:
    """
    Extract the an username from telethon entity object.
    """
    if entity.username:
        return entity.username
    elif entity.usernames:
        return entity.usernames[0].username
    else:
        return None


@overload
def clear_dict(value: dict[str, Any]) -> dict[str, Any]: ...

@overload
def clear_dict(value: list[Any] | tuple[Any, ...]) -> list[Any]: ...

@overload
def clear_dict(value: datetime | date | bytes) -> str: ...

def clear_dict(value: dict[str, Any] | list[Any] | tuple[Any] | datetime | date | bytes) -> dict[str, Any] | list[Any] | str:
    """
    Recursively iterates through a *value*, removes the reserved keys ‘_’
    and converts the values to JSON-compatible types.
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