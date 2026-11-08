from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import UserIdOrUsername

from config import RE_USERNAME


def clear_uid(uid: UserIdOrUsername) -> UserIdOrUsername:
    """
    Чистит *uid* от лишнего, например от символа собачки в начале.
    """
    uid = str(uid)

    uid = uid.removeprefix('@')#.lower()
    uid = uid.removeprefix('-100')

    return strtoint(uid) or uid

def is_result_error(obj) -> bool:
    """
    Проверяет если *obj* является словарём ошибки (:class:`typedefs.HttpError`).
    """
    if isinstance(obj, dict) and 'error' in obj:
        return True
    return False

def validate_username(username: str) -> bool:
    """
    Проверяет *username* на соответствие правилам username'ов телеграма.
    """
    return bool(RE_USERNAME.fullmatch(username))

def strtoint(string: str) -> int | None:
    if string.isdigit(): return int(string)