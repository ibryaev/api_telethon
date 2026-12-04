from __future__ import annotations
from dotenv import load_dotenv; load_dotenv()
from os import getenv


TELEGRAM_API_ID: int = int(getenv('TELEGRAM_API_ID', 0))
"""API ID, received from my.telegram.org"""
TELEGRAM_API_HASH: str = getenv('TELEGRAM_API_HASH', '')
"""API HASH, received from my.telegram.org"""

PROXY_ADDRESS: str | None = getenv('PROXY_ADDRESS', None)
"""Proxy server address"""
_proxy_port: int = int(getenv('PROXY_PORT', 0))
PROXY_PORT: int | None = None if not _proxy_port else _proxy_port
"""Proxy server port"""
PROXY_USERNAME: str | None = getenv('PROXY_USERNAME', None)
"""Proxy username"""
PROXY_PASSWORD: str | None = getenv('PROXY_PASSWORD', None)
"""Proxy password"""

API_ADDRESS: str = getenv('API_ADDRESS', '127.0.0.1')
"""API deploy address"""
API_PORT: int = int(getenv('API_PORT', 8000))
"""API deploy port"""
API_ROOT_PATH: str = '/' + getenv('API_ROOT_PATH', '').strip('/')
"""API deploy root path, e.g. `/api`"""
API_VERSION: str = getenv('API_VERSION', 'Modified')

CACHE_MAXIMUM_SIZE: int = int(getenv('CACHE_MAXIMUM_SIZE', 7))
"""Maximum size for cache dicts"""