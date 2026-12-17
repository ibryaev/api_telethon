from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon.types import User, Channel # type: ignore[import-untyped]
    from typedefs import UserAiogram, ChatAiogram

from enums import ChatType


def _username(entity: User | Channel) -> str | None:
    if entity.username:
        return entity.username
    elif entity.usernames:
        return entity.usernames[0].username
    else:
        return None

def user_aiogram(user_telethon: User) -> UserAiogram:
    return {
        'id': user_telethon.id,
        'is_bot': user_telethon.bot,
        'first_name': user_telethon.first_name,
        'last_name': user_telethon.last_name,
        'username': _username(user_telethon),
        'language_code': user_telethon.lang_code,
        'is_premium': user_telethon.premium,
        'added_to_attachment_menu': user_telethon.attach_menu_enabled
    }

def chat_aiogram(chat_telethon: Channel) -> ChatAiogram:
    return {
        'id': chat_telethon.id,
        'type': ChatType.SUPERGROUP,
        'title': chat_telethon.title,
        'username': _username(chat_telethon),
        'first_name': None,
        'last_name': None,
        'is_forum': chat_telethon.forum,
        'is_direct_messages': False
    }