from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import HttpError, IdOrUsername

from telethon.types import User

from config import CACHE_MAXIMUM_SIZE
from singleton import get_th


_cache_get_user: dict[IdOrUsername, User | tuple[User, tuple] | HttpError] = {}


async def get_user(uid: IdOrUsername, return_full_info: bool = False) -> User | tuple[User, tuple] | HttpError:
    """
    Получение информации о пользователе по его username.

    **Используется кэширование данных.**

    :param IdOrUsername uid: Username искомого пользователя.
    :param bool return_full_info: Если :code:`True`, то будет совершён дополнительный запрос для получения полной информации об аккаунте.
    :return User: Базовая информация учётной записи.
    :return tuple[User, tuple]: Базовая и полная информация об учётной записи.
    :return HttpError: Возникла ошибка.
    """
    th = get_th()

    # Поиск информации в кэше
    if uid in _cache_get_user:
        user = _cache_get_user[uid]
        if isinstance(user, User) and return_full_info: pass        # В кэше базовая инфа, а нужна полная
        elif isinstance(user, tuple) and not return_full_info: pass # В кэше полная инфа, а нужна базовая
        else: return _cache_get_user[uid]

    user = await th.get_user(uid, return_full_info)

    # Непосредственно кэширование
    if len(_cache_get_user) >= CACHE_MAXIMUM_SIZE:
        del _cache_get_user[next(iter(_cache_get_user))] # Удаление первого элемента
    _cache_get_user[uid] = user

    return user