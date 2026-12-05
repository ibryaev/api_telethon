# mypy: disable-error-code="import-untyped"

from __future__ import annotations
from typing import (
    TYPE_CHECKING,
    overload,
    Literal, Any
)

if TYPE_CHECKING:
    from typedefs import (
        UserIdUnion,
        Proxy
    )

from telethon import TelegramClient
from telethon.types import User, UserFull
from telethon.tl.functions.users import GetFullUserRequest

from config import CACHE_MAXIMUM_SIZE
from typedefs import UserId, UserUsername


class TelethonHandlers:
    def __init__(
        self,
        api_id: int,
        api_hash: str,
        proxy: Proxy | None
    ) -> None:
        self._client = TelegramClient(
            session='api_telethon',
            api_id=api_id,
            api_hash=api_hash,
            proxy=proxy
        )

        self._cache_id_username: dict[UserId, UserUsername] = {}
        self._cache_username_id: dict[UserUsername, UserId] = {}

        # TODO Optimize cache if user had a bunch of usernames
        self._cache_get_user: dict[UserIdUnion, User] = {}
        self._cache_get_full_user: dict[UserIdUnion, UserFull] = {}

    async def start(self) -> None:
        return await self._client.start()

    async def disconnect(self) -> None:
        return await self._client.disconnect()


    def _cache_clear(self, *caches: dict[Any, Any], clear_cache_usernames: bool = False) -> None:
        for cache in caches:
            if len(cache) >= CACHE_MAXIMUM_SIZE:
                cache.pop(next(iter(cache)), None)

        if clear_cache_usernames:
            if len(self._cache_id_username) >= CACHE_MAXIMUM_SIZE:
                deleted_username = self._cache_id_username.pop(next(iter(self._cache_id_username)), None)
                if deleted_username: self._cache_username_id.pop(deleted_username, None)
            if len(self._cache_username_id) >= CACHE_MAXIMUM_SIZE:
                deleted_id = self._cache_username_id.pop(next(iter(self._cache_username_id)), None)
                if deleted_id: self._cache_id_username.pop(deleted_id, None)

    def _cache_username(self, user: User) -> None:
        if user.username:
            self._cache_username_id[user.username] = user.id
            self._cache_id_username[user.id] = user.username

    def _cache_get_alt_key(self, uid: UserIdUnion) -> UserIdUnion | None:
        alt_key: UserIdUnion | None = None

        if isinstance(uid, UserId) and uid in self._cache_id_username:
            alt_key = self._cache_id_username[uid]
        elif isinstance(uid, UserUsername) and uid in self._cache_username_id:
            alt_key = self._cache_username_id[uid]

        return alt_key


    @overload
    async def get_user(self, uid: UserIdUnion, *, return_with_full: Literal[True]) -> tuple[User, UserFull]: ...

    @overload
    async def get_user(self, uid: UserIdUnion, *, return_with_full: Literal[False]) -> User: ...

    async def get_user(self, uid: UserIdUnion, *, return_with_full: bool) -> User | tuple[User, UserFull]:
        """
        Find user by his ID or username.

        Telethon method: :meth:`telethon.TelegramClient.get_entity`

        :param UserIdUnion uid: User's ID or username.
        :param bool = False return_with_full: Do an additional request, to get the user full info (:meth:`get_full_user`)?
        :return :class:`telethon.types.User`: If *return_with_full* equals `False`.
        :return tuple[:class:`telethon.types.User`, :class:`telethon.types.UserFull`]: If *return_with_full* equals `True`.
        :raise TypeError: If *uid* isn't related with class :class:`telethon.types.User`.
        """
        async def get_cached_data(uid: UserIdUnion) -> User | tuple[User, UserFull]:
            user = self._cache_get_user[uid]
            if return_with_full:
                return (user, await self.get_full_user(user))
            return user

        if uid in self._cache_get_user:
            return await get_cached_data(uid)
        else:
            alt_key = self._cache_get_alt_key(uid)
            if alt_key is not None:
                return await get_cached_data(alt_key)

        try:
            user = await self._client.get_entity(uid)

            if not isinstance(user, User):
                raise TypeError(f'\'{uid}\' isn\'t related with user')

            if return_with_full:
                result = (user, await self.get_full_user(user))
            else:
                result = user

            self._cache_get_user[uid] = result
            self._cache_username(user)
            self._cache_clear(self._cache_get_user, clear_cache_usernames=True)

            return result

        except ValueError:
            raise
            #return {'error': {'code': 404, 'message': f'\'{uid}\' doesn\'t exist or private. If you provided ID, try to provide @username'}}
        except KeyError:
            raise
        except Exception:
            raise
            #print(f'Unexpected error - {e}')
            #return {'error': {'code': 500, 'message': f'An unexpected error has occurred'}}

    async def get_full_user(self, user: User) -> UserFull:
        """
        Get *user*'s full info.

        Telethon method: :class:`telethon.tl.functions.users.GetFullUserRequest`

        :param :class:`telethon.types.User` user: Search full info of this user.
        :return :class:`telethon.types.UserFull`: Finded *user*'s full info.
        """
        if user.id in self._cache_get_full_user:
            return self._cache_get_full_user[user.id]
        elif user.username in self._cache_get_full_user:
            return self._cache_get_full_user[user.username]

        try:
            result = await self._client(GetFullUserRequest(user))

            self._cache_get_full_user[user.id] = result
            self._cache_username(user)
            self._cache_clear(self._cache_get_full_user, clear_cache_usernames=True)

            return result

        except ValueError:
            raise
            #return {'error': {'code': 404, 'message': f'User doesn\'t exist'}}
        except KeyError:
            raise
        except Exception:
            raise
            #print(f'Unexpected error - {e}')
            #return {'error': {'code': 500, 'message': f'An unexpected error has occurred'}}