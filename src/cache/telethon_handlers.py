from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import IdOrUsername

from telethon.types import User

from config import CACHE_MAXIMUM_SIZE
from typedefs import HttpError, UserFullInfo
from singleton import get_th


_cache_id_username: dict[int, str] = {}
_cache_username_id: dict[str, int] = {}

_cache_get_user: dict[IdOrUsername, User | UserFullInfo | HttpError] = {}


def _is_http_error(obj) -> bool:
    return isinstance(obj, dict)


async def get_user(uid: IdOrUsername, return_full_info: bool = False) -> User | UserFullInfo | HttpError:
    """
    Получение информации о пользователе по его id или username.

    **Используется кэширование данных.**

    :param IdOrUsername uid: Username искомого пользователя.
    :param bool return_full_info: Если :code:`True`, то будет совершён дополнительный запрос для получения полной информации об аккаунте.
    :return User: Базовая информация учётной записи.
    :return UserFullInfo: Базовая и полная информация об учётной записи.
    :return HttpError: Возникла ошибка.
    """
    th = get_th()

    async def search_in_cache(uid: IdOrUsername):
        """Поиск информации в кэше."""
        cached_data = _cache_get_user[uid]

        if isinstance(cached_data, User) and return_full_info:
            # В кэше базовая инфа, а нужна полная - дополучение полной инфы
            result = (cached_data, await th.get_full_info(cached_data))
            _cache_get_user[uid] = result
            return result

        elif _is_http_error(cached_data) and not return_full_info:
            # В кэше полная инфа, а нужна базовая - возврат базовой инфы
            return _cache_get_user[uid][0]

        else: return cached_data

    # Подбор ключа для получения закэшированной информации
    if uid in _cache_get_user: return await search_in_cache(uid)
    else:
        alt_key: IdOrUsername | None = None
        if isinstance(uid, int) and uid in _cache_id_username:
            alt_key = _cache_id_username[uid]
        elif isinstance(uid, str) and uid in _cache_username_id:
            alt_key = _cache_username_id[uid]
        if alt_key is not None and alt_key in _cache_get_user:
            return await search_in_cache(alt_key)

    result = await th.get_user(uid, return_full_info)

    if _is_http_error(result): return result # Ошибка не кэшируется

    # Установление связей ID и username
    # По сути тоже часть кэширования
    user = result if isinstance(result, User) else result[0]
    if user.username:
        _cache_username_id[user.username] = user.id
        _cache_id_username[user.id] = user.username

    # Очистка кэша
    if len(_cache_get_user) >= CACHE_MAXIMUM_SIZE:
        oldest_key = next(iter(_cache_get_user)) # Нахождение первого (то бишь самого старого) элемента в словаре
        deleted_data = _cache_get_user.pop(oldest_key)

        # Чистка кэша связей от удалённого пользователя
        if _is_http_error(deleted_data):
            deleted_user = deleted_data if isinstance(deleted_data, User) else deleted_data[0]
            if deleted_user.username:
                _cache_username_id.pop(deleted_user.username, None)
                _cache_id_username.pop(deleted_user.id, None)

    _cache_get_user[uid] = result # Непосредственно кэширование

    return result