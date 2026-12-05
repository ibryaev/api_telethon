from .users import UserId, UserUsername, UserIdUnion
from .chats import ChatId, ChatUsername, ChatIdUnion

from .proxy import Proxy
from .aiogram import UserAiogram

from .api_results import (
    Result,
    ResultInt, ResultStr, ResultBool,
    ResultDict, ResultListStr
)

__all__ = (
    'UserId', 'UserUsername', 'UserIdUnion',
    'ChatId', 'ChatUsername', 'ChatIdUnion',
    'Proxy',
    'UserAiogram',
    'Result',
    'ResultInt', 'ResultStr', 'ResultBool',
    'ResultDict', 'ResultListStr',
)