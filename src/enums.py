from __future__ import annotations
from enum import StrEnum


class EntityType(StrEnum):
    NOT_SPECIFIED = 'Entity'
    USER = 'User'
    MEGAGROUP = 'Megagroup'
    MESSAGE = 'Message'

class ChatType(StrEnum):
    """
    Source: https://docs.aiogram.dev/en/latest/api/enums/chat_type.html
    """
    PRIVATE = 'private'
    GROUP = 'group'
    SUPERGROUP = 'supergroup'
    CHANNEL = 'channel'

class SupportedIntegrations(StrEnum):
    TELETHON = 'telethon'
    AIOGRAM = 'aiogram'