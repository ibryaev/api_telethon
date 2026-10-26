from .result_bool import ResultBool
from .result_int import ResultInt

from .result_user import ResultUser
from .result_aiogram_user import ResultAiogramUser

from .http_error import HttpError

from .id_or_username import IdOrUsername

from .user_full_info import UserFullInfo


__all__: tuple[str] = (
    'ResultBool', 'ResultInt',
    'ResultUser', 'ResultAiogramUser',
    'HttpError',
    'IdOrUsername',
    'UserFullInfo',
)