# mypy: disable-error-code="import-untyped"

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from config import API_VERSION
from singleton import get_tl
from models import RequestGetUser, RequestUID
from typedefs import (
    UserUsername,
    UserAiogram,
    ResultBool, ResultInt, ResultStr,
    ResultDict, ResultListStr
)
import errors
import utils


router: APIRouter = APIRouter()


def _specify_error(e: Exception) -> HTTPException:
    status_code: int = 500

    if isinstance(e, errors.ApiTelethonNotFoundError) or isinstance(e, errors.ApiTelethonInvalidIDError):
        status_code = 400

    return HTTPException(status_code, str(e))


@router.get('/')
def ping_server() -> ResultBool:
    """
    Check API status.
    """
    return ResultBool(
        version=API_VERSION,
        result=True
    )


@router.post('/get_user')
async def get_user(request: RequestGetUser) -> ResultDict:
    """
    Find user by his ID or username. Can return telethon user object or aiogram user object, depending on request.return_type.
    """
    try:
        tl = get_tl()

        uid = request.uid
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
        user_dict = user.to_dict()

        if request.return_type == 'telethon':
            result = user_dict if request.return_raw else utils.clear_dict(user_dict)
        elif request.return_type == 'aiogram':
            user_aiogram: UserAiogram = {
                'id': user.id,
                'is_bot': user.bot,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'username': user.username,
                'language_code': user.lang_code,
                'is_premium': user.premium,
                'added_to_attachment_menu': user.attach_menu_enabled,
                'can_join_groups': None,
                'can_read_all_group_messages': None,
                'supports_guest_queries': user.bot_guestchat,
                'supports_inline_queries': None,
                'can_connect_to_business': user.bot_business,
                'has_main_web_app': user.bot_has_main_app,
                'has_topics_enabled': user.bot_forum_view,
                'allows_users_to_create_topics': user.bot_forum_can_manage_topics,
                'can_manage_bots': user.bot_can_manage_bots,
                'supports_join_request_queries': None
            }
            result = user_aiogram
        else:
            raise HTTPException(400, 'The request type is neither \'telethon\' nor \'aiogram\'')
    except Exception as e:
        raise _specify_error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }


@router.post('/get_id')
async def get_id(request: RequestUID) -> ResultInt:
    """
    Instead of a user's username, returns only their ID.
    """
    try:
        tl = get_tl()

        uid = request.uid
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
    except Exception as e:
        raise _specify_error(e)
    else:
        return {
            'version': API_VERSION,
            'result': user.id
        }

@router.post('/get_username')
async def get_username(request: RequestUID) -> ResultStr:
    """
    Instead of a user's ID, returns only their username.
    """
    try:
        tl = get_tl()

        uid = request.uid
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
    except Exception as e:
        raise _specify_error(e)
    else:
        return {
            'version': API_VERSION,
            'result': user.username
        }

@router.post('/get_usernames')
async def get_usernames(request: RequestUID) -> ResultListStr:
    """
    Instead of a user's ID or username, returns only their usernames.
    """
    try:
        tl = get_tl()

        uid = request.uid
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
        result: list[str] | list = []

        if user.usernames:
            result = [username.username for username in user.usernames]
        elif user.username:
            result = [user.username]
    except Exception as e:
        raise _specify_error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }