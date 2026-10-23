from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import HttpError

from telethon import TelegramClient
from telethon.types import User
from telethon.tl.functions.users import GetFullUserRequest
from telethon.errors import UsernameNotOccupiedError

from utils import clear_username


class TelethonHandlers:
    def __init__(
        self,
        api_id: int,
        api_hash: str,
        proxy: tuple | dict
    ) -> None:
        self._api_id=api_id
        self._api_hash=api_hash
        self._proxy=proxy

        self._client = TelegramClient(
            session='telethon',
            api_id=self._api_id,
            api_hash=self._api_hash,
            proxy=self._proxy
        )

    async def start(self) -> None:
        await self._client.start()

    async def disconnect(self) -> None:
        await self._client.disconnect()


    async def get_user_by_username(self, username: str, return_full_info: bool = False) -> User | tuple[User, tuple] | HttpError:
        """
        Получение информации о пользователе по его username.

        :param str username: Username искомого пользователя.
        :param bool return_full_info: Если :code:`True`, то будет совершён дополнительный запрос для получения полной информации об аккаунте.
        :return User: Базовая информация учётной записи.
        :return tuple[User, tuple]: Базовая и полная информация об учётной записи.
        :return HttpError: Возникла ошибка.
        """
        try:
            username = clear_username(username)
            
            # Основная информация
            user = await self._client.get_entity(username)

            if not isinstance(user, User):
                return {'error': {'code': 409, 'message': f'Username \'{username}\' isn\'t owned by an user'}}

            if return_full_info:
                # Полная информация
                user_full_info = await self._client(GetFullUserRequest(user))

            if return_full_info:
                return user, user_full_info
            return user
            
        except UsernameNotOccupiedError:
            return {'error': {'code': 404, 'message': f'Username \'{username}\' doesn\'t exist'}}
        except ValueError:
            return {'error': {'code': 404, 'message': f'Incorrect username format or username \'{username}\' doesn\'t exist'}}
        except Exception as e:
            print(f'Unexpected error - {e}')
            return {'error': {'code': 500, 'message': f'An unexpected error has occured'}}