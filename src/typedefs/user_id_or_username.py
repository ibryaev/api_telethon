from __future__ import annotations
from typing import TypeAlias

from .user_id import UserId
from .user_username import UserUsername


UserIdOrUsername: TypeAlias = UserUsername | UserId