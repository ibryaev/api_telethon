from __future__ import annotations

from config import RE_USERNAME


def clear_username(username: str) -> str:
    """
    Чистит *username* от лишнего, например от символа собачки в начале.
    """
    return username.lstrip('@')#.lower()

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