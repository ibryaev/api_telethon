from .result_int import ResultInt
from .result_str import ResultStr
from .result_bool import ResultBool

from .result_user import ResultUser
from .result_user_aiogram import ResultUserAiogram

from .result_usernames import ResultUsernames


__all__: tuple[str] = (
    'ResultInt', 'ResultStr', 'ResultBool',
    'ResultUser', 'ResultUserAiogram',
    'ResultUsernames',
)