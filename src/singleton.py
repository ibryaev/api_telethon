from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon_handlers import TelethonHandlers


_th: TelethonHandlers | None = None


def set_th(th: TelethonHandlers) -> None:
    global _th
    _th = th

def get_th() -> TelethonHandlers:
    global _th

    if _th is None:
        raise ValueError('Singleton error: Object th (TelethonHandlers) is not provided')

    return _th