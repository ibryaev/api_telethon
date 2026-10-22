from __future__ import annotations

from telethon import TelegramClient
from telethon.tl.types import User
#from telethon.tl.functions.users import GetFullUserRequest
from telethon.errors import UsernameNotOccupiedError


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

        self.client = TelegramClient(
            session='telethon',
            api_id=self._api_id,
            api_hash=self._api_hash,
            proxy=self._proxy
        )

    async def start(self) -> None:
        await self.client.start()

    async def disconnect(self) -> None:
        await self.client.disconnect()


    async def get_user_info(self, username: str) -> User:
        try:
            clean_username = username.lstrip('@')
            
            # Основная информация
            user: User = await self.client.get_entity(clean_username)
            # Полная информация
            # full_user = await self.client(GetFullUserRequest(user))

            return user

            # Выводим данные в красивом формате
            print(user)
            print("\n" + "="*35)
            print(full_user)
            # print(f"👤 Информация о @{clean_username}")
            # print("="*35)
            # print(f"🆔 ID:           {user.id}")
            # print(f"👤 Имя:          {user.first_name or 'Не указано'}")
            # print(f"👥 Фамилия:      {user.last_name or 'Не указана'}")
            # print(f"🔗 Username:     @{user.username or 'Отсутствует'}")
            # print(f"📱 Телефон:      {user.phone or 'Скрыт настройками приватности'}")
            # print(f"⭐ Telegram Premium: {'Да' if user.premium else 'Нет'}")
            # print(f"✅ Верифицирован:   {'Да' if user.verified else 'Нет'}")
            # print(f"📝 Био (О себе): {full_user.full_user.about or 'Не указано'}")
            # print("="*35 + "\n")
            
        except UsernameNotOccupiedError:
            print(f'\nUsername @{clean_username} не существует или не принадлежит пользователю')
        except ValueError:
            print(f'\nНеверный формат username')
        except Exception as e:
            print(f'\nПроизошла непредвиденная ошибка: {e}')