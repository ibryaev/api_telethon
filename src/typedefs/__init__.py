from .users import UserId, UserUsername, UserIdUnion
from .chats import ChatId, ChatUsername, ChatIdUnion

from .proxy import Proxy
from .aiogram import UserAiogram, ChatAiogram

from .api_results import (
    Result,
    ResultInt, ResultStr,# ResultBool,
    ResultDict, ResultListStr,
    ResultDictPing
)

__all__ = (
    'UserId', 'UserUsername', 'UserIdUnion',
    'ChatId', 'ChatUsername', 'ChatIdUnion',
    'Proxy',
    'UserAiogram', 'ChatAiogram',
    'Result',
    'ResultInt', 'ResultStr',# 'ResultBool',
    'ResultDict', 'ResultListStr',
    'ResultDictPing',
)