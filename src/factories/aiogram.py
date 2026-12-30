from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon.types import ( # type: ignore[import-untyped]
        User as UserTelethon,
        Channel as ChannelTelethon
    )
    from typedefs import UserAiogram, ChatAiogram

from enums import ChatType
from utils import extract_username


def user_aiogram(user_telethon: UserTelethon) -> UserAiogram:
    return {
        'id': user_telethon.id,
        'is_bot': user_telethon.bot,
        'first_name': user_telethon.first_name,
        'last_name': user_telethon.last_name,
        'username': extract_username(user_telethon),
        'language_code': user_telethon.lang_code,
        'is_premium': user_telethon.premium,
        'added_to_attachment_menu': user_telethon.attach_menu_enabled
    }

def chat_aiogram(chat_telethon: ChannelTelethon) -> ChatAiogram:
    return {
        'id': chat_telethon.id,
        'type': ChatType.SUPERGROUP,
        'title': chat_telethon.title,
        'username': extract_username(chat_telethon),
        'first_name': None,
        'last_name': None,
        'is_forum': chat_telethon.forum,
        'is_direct_messages': False
    }