from .telegram import Id, Username, IdOrUsername
from .users import UserId, UserUsername, UserIdUnion
from .chats import ChatId, ChatUsername, ChatIdUnion

from .proxy import Proxy
from .aiogram import UserAiogram, ChatAiogram

from .api_results import (
    Result,
    ResultInt, ResultStr,# ResultBool,
    ResultDict, ResultListStr,
    ResultDictPing,
    ResultNone
)

__all__ = (
    'Id', 'Username', 'IdOrUsername',
    'UserId', 'UserUsername', 'UserIdUnion',
    'ChatId', 'ChatUsername', 'ChatIdUnion',
    'Proxy',
    'UserAiogram', 'ChatAiogram',
    'Result',
    'ResultInt', 'ResultStr',# 'ResultBool',
    'ResultDict', 'ResultListStr',
    'ResultDictPing',
    'ResultNone',
)