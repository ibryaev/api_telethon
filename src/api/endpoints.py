from __future__ import annotations
from typing import overload

from fastapi import APIRouter, HTTPException

from config import API_VERSION, API_TITLE, API_DESCRIPTION, API_GIT_REMOTE_URL
from singleton import get_tl
from models import RequestGetEntity, RequestID
from typedefs import (
    UserUsername, ChatId,
    UserAiogram, ChatAiogram,
    ResultInt, ResultStr,# ResultBool,
    ResultDict, ResultListStr,
    ResultDictPing
)
from enums import ChatType, SupportedIntegrations
from errors import ApiTelethonBaseError
import utils


router: APIRouter = APIRouter()


@overload
def _error(e: ApiTelethonBaseError) -> HTTPException: ...

@overload
def _error(e: Exception) -> Exception: ...

def _error(e: ApiTelethonBaseError | Exception) -> HTTPException | Exception:
    if isinstance(e, ApiTelethonBaseError):
        return HTTPException(e.status_code, e.detail)
    else:
        return e


@router.get('/')
def ping_server() -> ResultDictPing:
    """
    Check API status.
    """
    return ResultDictPing(
        version=API_VERSION,
        result={
            'title': API_TITLE,
            'description': API_DESCRIPTION,
            'git_remote_url': API_GIT_REMOTE_URL,
            'version': API_VERSION
        }
    )

@router.get('/integrations')
def supported_integrations() -> ResultListStr:
    """
    Get list of supported integrations.
    """
    return ResultListStr(
        version=API_VERSION,
        result=[v for v in SupportedIntegrations]
    )


@router.post('/get_user')
async def get_user(request: RequestGetEntity) -> ResultDict:
    """
    Find user by his ID or username. Can return telethon user object or aiogram user object, depending on request.return_type.
    """
    try:
        tl = get_tl()

        uid = request.id
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
        user_dict = user.to_dict()

        if request.integration == 'telethon':
            result = user_dict if request.return_raw else utils.clear_dict(user_dict)
        elif request.integration == 'aiogram':
            user_aiogram: UserAiogram = {
                'id': user.id,
                'is_bot': user.bot,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'username': user.username,
                'language_code': user.lang_code,
                'is_premium': user.premium,
                'added_to_attachment_menu': user.attach_menu_enabled
            }
            result = user_aiogram
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }

@router.post('/get_chat')
async def get_chat(request: RequestGetEntity) -> ResultDict:
    """
    Find supergroup by his ID or username. Can return telethon channel object or aiogram chat object, depending on request.return_type.
    """
    try:
        tl = get_tl()

        сid = request.id
        if isinstance(сid, ChatId):
            сid = utils.shifted_cid(сid)

        chat = await tl.get_chat(сid, return_with_full=False)
        chat_dict = chat.to_dict()

        if request.integration == 'telethon':
            result = chat_dict if request.return_raw else utils.clear_dict(chat_dict)
        elif request.integration == 'aiogram':
            chat_aiogram: ChatAiogram = {
                'id': chat.id,
                'type': ChatType.SUPERGROUP,
                'title': chat.title,
                'username': chat.username,
                'first_name': None,
                'last_name': None,
                'is_forum': chat.forum,
                'is_direct_messages': False
            }
            result = chat_aiogram
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }


@router.post('/get_id')
async def get_id(request: RequestID) -> ResultInt:
    """
    Instead of a user's username, returns only their ID.
    """
    try:
        tl = get_tl()

        uid = request.id
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': user.id
        }

@router.post('/get_username')
async def get_username(request: RequestID) -> ResultStr:
    """
    Instead of a user's ID, returns only their username.
    """
    try:
        tl = get_tl()

        uid = request.id
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': user.username
        }

@router.post('/get_usernames')
async def get_usernames(request: RequestID) -> ResultListStr:
    """
    Instead of a user's ID or username, returns only their usernames.
    """
    try:
        tl = get_tl()

        uid = request.id
        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
        result: list[str] | list = []

        if user.usernames:
            result = [username.username for username in user.usernames]
        elif user.username:
            result = [user.username]
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }