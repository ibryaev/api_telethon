from __future__ import annotations
from dotenv import load_dotenv; load_dotenv()
from os import getenv
from re import compile as re_compile

from telethon_handlers import TelethonHandlers


_TG_API_ID: int = int(getenv('TG_API_ID'))
_TG_API_HASH: str = getenv('TG_API_HASH')

_PROXY_ADDR: str = getenv('PROXY_ADDR', None)
_PROXY_PORT: int = int(getenv('PROXY_PORT', None))
_PROXY_USERNAME: str = getenv('PROXY_USERNAME', None)
_PROXY_PASSWORD: str = getenv('PROXY_PASSWORD', None)

API_DOMAIN: str = getenv('API_DOMAIN', '127.0.0.1')
API_PORT: int = int(getenv('API_PORT', '8000'))
API_ROOT_PATH: str = getenv('API_ROOT_PATH', '')


CACHE_MAXIMUM_SIZE: int = int(getenv('CACHE_MAXIMUM_SIZE', '7'))


_proxy: dict | None = None
if _PROXY_ADDR and _PROXY_PORT:
    _proxy = {
        'proxy_type': 'socks5',
        'addr': _PROXY_ADDR,
        'port': _PROXY_PORT,
        'username': _PROXY_USERNAME,
        'password': _PROXY_PASSWORD
    }

th = TelethonHandlers(
    api_id=_TG_API_ID,
    api_hash=_TG_API_HASH,
    proxy=_proxy
)


RE_USERNAME = re_compile(r"^[A-Za-z][A-Za-z0-9_]{3,31}$")