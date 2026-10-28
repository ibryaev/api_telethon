from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import HttpError, UserFullInfo, UserIdOrUsername

from telethon import TelegramClient
from telethon.types import User
from telethon.tl.functions.users import GetFullUserRequest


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


    async def get_user(self, uid: UserIdOrUsername, return_full_info: bool = False) -> User | UserFullInfo | HttpError:
        """
        Получение информации о пользователе по его id или username.

        :param IdOrUsername uid: Username искомого пользователя.
        :param bool return_full_info: Если :code:`True`, то будет совершён дополнительный запрос для получения полной информации об аккаунте.
        :return User: Базовая информация учётной записи.
        :return UserFullInfo: Базовая и полная информация об учётной записи.
        :return HttpError: Возникла ошибка.
        """
        try:
            # Основная информация
            user = await self._client.get_entity(uid)

            if not isinstance(user, User):
                return {'error': {'code': 409, 'message': f'\'{uid}\' isn\'t related with user'}}

            if return_full_info:
                # Полная информация
                user_full_info = await self._client(GetFullUserRequest(user))

            if return_full_info:
                return user, user_full_info
            return user

        except ValueError:
            return {'error': {'code': 404, 'message': f'\'{uid}\' doesn\'t exist or private. If you provided ID, try to provide @username'}}
        except Exception as e:
            print(f'Unexpected error - {e}')
            return {'error': {'code': 500, 'message': f'An unexpected error has occurred'}}

    async def get_full_info(self, user: User) -> list | HttpError:
        """
        Получение полной информации о пользователе.

        :return list: Полная информация об учётной записи.
        :return HttpError: Возникла ошибка.
        """
        try:
            return await self._client(GetFullUserRequest(user))

        except ValueError:
            return {'error': {'code': 404, 'message': f'User doesn\'t exist'}}
        except Exception as e:
            print(f'Unexpected error - {e}')
            return {'error': {'code': 500, 'message': f'An unexpected error has occurred'}}