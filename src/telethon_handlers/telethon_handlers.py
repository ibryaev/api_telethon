# mypy: disable-error-code="import-untyped"

from __future__ import annotations
from typing import (
    TYPE_CHECKING,
    overload,
    Literal, Any
)

if TYPE_CHECKING:
    from telethon.types import UserFull
    from telethon.tl.types.messages import ChatFull
    from typedefs import (
        UserIdUnion, ChatIdUnion,
        Proxy
    )

from telethon import TelegramClient
from telethon.types import User, Channel
from telethon.tl.types import PeerUser, PeerChannel
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.functions.channels import GetFullChannelRequest

from config import CACHE_MAXIMUM_SIZE
from typedefs import (
    UserId, UserUsername,
    ChatId, ChatUsername
)
from enums import EntityType
import errors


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

        self._cache_user_id_username: dict[UserId, UserUsername] = {}
        self._cache_user_username_id: dict[UserUsername, UserId] = {}
        self._cache_chat_id_username: dict[ChatId, ChatUsername] = {}
        self._cache_chat_username_id: dict[ChatUsername, ChatId] = {}

        # TODO Optimize cache if entity had a bunch of usernames
        self._cache_get_user: dict[UserIdUnion, User] = {}
        self._cache_get_full_user: dict[UserIdUnion, UserFull] = {}
        self._cache_get_chat: dict[ChatIdUnion, Channel] = {}
        self._cache_get_full_chat: dict[ChatIdUnion, ChatFull] = {}

    async def start(self) -> None:
        return await self._client.start()

    async def disconnect(self) -> None:
        return await self._client.disconnect()


    def _cache_clear(self, *caches: dict[Any, Any], clear_cache_usernames: bool = False) -> None:
        for cache in caches:
            if len(cache) >= CACHE_MAXIMUM_SIZE:
                cache.pop(next(iter(cache)), None)

        if clear_cache_usernames:
            if len(self._cache_user_id_username) >= CACHE_MAXIMUM_SIZE:
                deleted_username = self._cache_user_id_username.pop(next(iter(self._cache_user_id_username)), None)
                if deleted_username: self._cache_user_username_id.pop(deleted_username, None)
            if len(self._cache_user_username_id) >= CACHE_MAXIMUM_SIZE:
                deleted_id = self._cache_user_username_id.pop(next(iter(self._cache_user_username_id)), None)
                if deleted_id: self._cache_user_id_username.pop(deleted_id, None)

    def _cache_user_username(self, user: User) -> None:
        if user.username:
            self._cache_user_username_id[user.username] = user.id
            self._cache_user_id_username[user.id] = user.username

    def _cache_chat_username(self, chat: Channel) -> None:
        if chat.username:
            self._cache_chat_username_id[chat.username] = chat.id
            self._cache_chat_id_username[chat.id] = chat.username

    def _cache_get_user_alt_key(self, uid: UserIdUnion) -> UserIdUnion | None:
        alt_key: UserIdUnion | None = None

        if isinstance(uid, UserId) and uid in self._cache_user_id_username:
            alt_key = self._cache_user_id_username[uid]
        elif isinstance(uid, UserUsername) and uid in self._cache_user_username_id:
            alt_key = self._cache_user_username_id[uid]

        return alt_key

    def _cache_get_chat_alt_key(self, cid: ChatIdUnion) -> ChatIdUnion | None:
        if isinstance(cid, int) and cid in self._cache_chat_id_username:
            return self._cache_chat_id_username[cid]
        elif isinstance(cid, str) and cid in self._cache_chat_username_id:
            return self._cache_chat_username_id[cid]
        return None


    @staticmethod
    def _specify_error(e: Exception, id: UserIdUnion | ChatIdUnion, entity_type: EntityType = EntityType.NOT_SPECIFIED) -> errors.ApiTelethonBaseError:
        if isinstance(e, ValueError):
            return errors.ApiTelethonNotFoundError(id, entity_type)
        elif isinstance(e, KeyError):
            return errors.ApiTelethonInvalidIDError()
        elif isinstance(e, TypeError):
            return errors.ApiTelethonExpectationError(id, entity_type)
        elif isinstance(e, Exception): # else
            return errors.ApiTelethonUnexpectedError()


    @overload
    async def get_user(self, uid: UserIdUnion, *, return_with_full: Literal[True]) -> tuple[User, UserFull]: ...

    @overload
    async def get_user(self, uid: UserIdUnion, *, return_with_full: Literal[False]) -> User: ...

    async def get_user(self, uid: UserIdUnion, *, return_with_full: bool) -> User | tuple[User, UserFull]:
        """
        Find user by its ID or username.

        Telethon method: :meth:`telethon.TelegramClient.get_entity`

        :param UserIdUnion uid: User's ID or username.
        :param bool = False return_with_full: Do an additional request, to get the user full info (:meth:`get_full_user`)?
        :return :class:`telethon.types.User`: If *return_with_full* equals `False`.
        :return tuple[:class:`telethon.types.User`, :class:`telethon.types.UserFull`]: If *return_with_full* equals `True`.
        :raise :class:`errors.ApiTelethonExpectationError`: If *uid* isn't related with class :class:`telethon.types.User`.
        """
        async def get_cached_data(uid: UserIdUnion) -> User | tuple[User, UserFull]:
            user = self._cache_get_user[uid]
            if return_with_full:
                return (user, await self.get_full_user(user))
            return user

        if uid in self._cache_get_user:
            return await get_cached_data(uid)
        else:
            alt_key = self._cache_get_user_alt_key(uid)
            if alt_key is not None:
                return await get_cached_data(alt_key)

        try:
            peer = PeerUser(uid) if isinstance(uid, UserId) else uid
            user = await self._client.get_entity(peer)

            if not isinstance(user, User):
                raise TypeError()

            if return_with_full:
                result = (user, await self.get_full_user(user))
            else:
                result = user

            self._cache_get_user[uid] = result
            self._cache_user_username(user)
            self._cache_clear(self._cache_get_user, clear_cache_usernames=True)

            return result

        except Exception as e:
            raise self._specify_error(e, uid, EntityType.USER)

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
            result: UserFull = await self._client(GetFullUserRequest(user))

            self._cache_get_full_user[user.id] = result
            self._cache_user_username(user)
            self._cache_clear(self._cache_get_full_user, clear_cache_usernames=True)

            return result

        except Exception as e:
            raise self._specify_error(e, user.id, EntityType.USER)


    @overload
    async def get_chat(self, cid: ChatIdUnion, *, return_with_full: Literal[True]) -> tuple[Channel, ChatFull]: ...

    @overload
    async def get_chat(self, cid: ChatIdUnion, *, return_with_full: Literal[False]) -> Channel: ...

    async def get_chat(self, cid: ChatIdUnion, *, return_with_full: bool = False) -> Channel | tuple[Channel, ChatFull]:
        """
        Find supergroup by its ID or username.

        Telethon method: :meth:`telethon.TelegramClient.get_entity`

        :param ChatIdUnion cid: Chat's ID (internal or marked '-100…') or username.
        :param bool return_with_full: Do an additional request to get full info (:meth:`get_full_chat`)?
        :return :class:`telethon.types.Channel`: If *return_with_full* is `False`.
        :return tuple[:class:`telethon.types.Channel`, :class:`telethon.types.ChatFull`]: If `True`.
        :raise :class:`errors.ApiTelethonExpectationError`: If *cid* isn't related with class :class:`telethon.types.Channel` or not megagroup.
        """
        async def get_cached_data(key: ChatIdUnion) -> Channel | tuple[Channel, ChatFull]:
            chat = self._cache_get_chat[key]
            if return_with_full:
                return (chat, await self.get_full_chat(chat))
            return chat

        if cid in self._cache_get_chat:
            return await get_cached_data(cid)
        else:
            alt_key = self._cache_get_chat_alt_key(cid)
            if alt_key is not None:
                return await get_cached_data(alt_key)

        try:
            peer = PeerChannel(cid) if isinstance(cid, ChatId) else cid
            entity = await self._client.get_entity(peer)

            if not isinstance(entity, Channel) or not entity.megagroup:
                raise TypeError()

            result = (entity, await self.get_full_chat(entity)) if return_with_full else entity

            self._cache_get_chat[cid] = entity
            self._cache_chat_username(entity)
            self._cache_clear(self._cache_get_chat, clear_cache_usernames=True)

            return result

        except Exception as e:
            raise self._specify_error(e, cid, EntityType.MEGAGROUP)

    async def get_full_chat(self, chat: Channel) -> ChatFull:
        """
        Get *chat*'s full info.

        Telethon method: :class:`telethon.tl.functions.channels.GetFullChannelRequest`

        :param :class:`telethon.types.Channel` user: Search full info of this user.
        :return :class:`telethon.types.ChatFull`: Finded *chat*'s full info.
        """
        if chat.id in self._cache_get_full_chat:
            return self._cache_get_full_chat[chat.id]
        if chat.username and chat.username in self._cache_get_full_chat:
            return self._cache_get_full_chat[chat.username]

        try:
            result: ChatFull = await self._client(GetFullChannelRequest(chat))

            self._cache_get_full_chat[chat.id] = result.full_chat
            self._cache_chat_username(chat)
            self._cache_clear(self._cache_get_full_chat, clear_cache_usernames=True)

            return result.full_chat

        except Exception as e:
            raise self._specify_error(e, chat.id, EntityType.MEGAGROUP)