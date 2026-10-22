from __future__ import annotations
from dotenv import load_dotenv; load_dotenv()
from os import getenv

TG_API_ID: int = int(getenv('TG_API_ID'))
TG_API_HASH: str = getenv('TG_API_HASH')

PROXY_ADDR: str = getenv('PROXY_ADDR', None)
PROXY_PORT: int = int(getenv('PROXY_PORT', None))
PROXY_USERNAME: str = getenv('PROXY_USERNAME', None)
PROXY_PASSWORD: str = getenv('PROXY_PASSWORD', None)