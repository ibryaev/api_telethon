from __future__ import annotations


def clear_username(username: str) -> str:
    """
    Чистит *username* от лишнего, например от символа собачки в начале.
    """
    return username.lstrip('@')#.lower()

def is_result_error(obj) -> bool:
    """Проверяет если *obj* является словарём ошибки (:class:`typedefs.HttpError`)."""
    if isinstance(obj, dict) and 'error' in obj:
        return True
    return False