from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon_handlers import TelethonHandlers


_tl: TelethonHandlers | None = None


def set_tl(tl: TelethonHandlers) -> None:
    global _tl
    _tl = tl

def get_tl() -> TelethonHandlers:
    global _tl

    if _tl is None:
        raise ValueError('Singleton error: Object tl (TelethonHandlers) is not provided')

    return _tl