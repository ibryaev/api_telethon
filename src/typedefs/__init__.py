from .proxy import Proxy
from .users import UserId, UserUsername, UserIdUnion
from .aiogram import UserAiogram
from .api_results import (
    Result,
    ResultInt, ResultStr, ResultBool,
    ResultDict, ResultListStr
)

__all__ = (
    'Proxy',
    'UserId', 'UserUsername', 'UserIdUnion',
    'UserAiogram',
    'Result',
    'ResultInt', 'ResultStr', 'ResultBool',
    'ResultDict', 'ResultListStr',
)