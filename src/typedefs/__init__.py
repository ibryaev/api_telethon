from .result_bool import ResultBool
from .result_int import ResultInt

from .result_aiogram_user import ResultAiogramUser

from .http_error import HttpError


__all__: tuple[str] = (
    'ResultBool', 'ResultInt',
    'ResultAiogramUser',
    'HttpError',
)