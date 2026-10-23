from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import HttpError

from telethon.types import User

from config import CACHE_MAXIMUM_SIZE
from singleton import get_th


_cache_get_user_by_username: dict[str, User | tuple[User, tuple] | HttpError] = {}


async def get_user_by_username(username: str, return_full_info: bool = False) -> User | tuple[User, tuple] | HttpError:
    """
    Получение информации о пользователе по его username.

    **Используется кэширование данных.**

    :param str username: Username искомого пользователя.
    :param bool return_full_info: Если :code:`True`, то будет совершён дополнительный запрос для получения полной информации об аккаунте.
    :return User: Базовая информация учётной записи.
    :return tuple[User, tuple]: Базовая и полная информация об учётной записи.
    :return HttpError: Возникла ошибка.
    """
    th = get_th()

    # Поиск информации в кэше
    if username in _cache_get_user_by_username:
        user = _cache_get_user_by_username[username]
        if isinstance(user, User) and return_full_info:
            pass
        elif isinstance(user, tuple) and not return_full_info:
            pass
        else:
            return _cache_get_user_by_username[username]

    user = await th.get_user_by_username(username, return_full_info)

    # Непосредственно кэширование
    if len(_cache_get_user_by_username) >= CACHE_MAXIMUM_SIZE:
        del _cache_get_user_by_username[next(iter(_cache_get_user_by_username))] # Удаление первого элемента
    _cache_get_user_by_username[username] = user

    return user