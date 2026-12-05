from __future__ import annotations
from enum import StrEnum


class EntityType(StrEnum):
    NOT_SPECIFIED = 'Entity'
    USER = 'User'
    CHAT = 'Chat'
    MESSAGE = 'Message'