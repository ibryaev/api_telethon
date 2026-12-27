from __future__ import annotations
from typing import overload

from fastapi import APIRouter, HTTPException

from config import API_VERSION, API_TITLE, API_DESCRIPTION, API_GIT_REMOTE_URL
from singleton import get_tl
from models import (
    RequestId, RequestUsername, RequestIdUnion,
    RequestGetEntity
)
from typedefs import (
    UserUsername,
    ChatId, ChatUsername,
    UserIdUnion, ChatIdUnion,
    ResultInt, ResultStr,# ResultBool,
    ResultDict, ResultListStr,
    ResultDictPing
)
from enums import SupportedIntegrations
from errors import ApiTelethonBaseError
import utils
import factories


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
    Get API hosting info.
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
    Find user by his ID or username. Can return telethon user object or aiogram user object, depending on :data:`RequestGetEntity.integration`.
    """
    try:
        tl = get_tl()
        uid: UserIdUnion = request.id

        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await tl.get_user(uid, return_with_full=False)
        user_dict = user.to_dict()

        if request.integration == 'telethon':
            result = user_dict if request.return_raw else utils.clear_dict(user_dict)
        elif request.integration == 'aiogram':
            result = factories.user_aiogram(user)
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
    Find supergroup by his ID or username. Can return telethon channel object or aiogram chat object, depending on :data:`RequestGetEntity.integration`.
    """
    try:
        tl = get_tl()
        cid: ChatIdUnion = request.id

        if isinstance(cid, ChatUsername):
            cid = utils.clear_username(cid)
        elif isinstance(cid, ChatId):
            cid = utils.shifted_cid(cid)

        chat = await tl.get_chat(cid, return_with_full=False)
        chat_dict = chat.to_dict()

        if request.integration == 'telethon':
            result = chat_dict if request.return_raw else utils.clear_dict(chat_dict)
        elif request.integration == 'aiogram':
            result = factories.chat_aiogram(chat)
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': result
        }


@router.post('/get_id')
async def get_id(request: RequestUsername) -> ResultInt:
    """
    Instead of a entity's username, returns only their ID.
    """
    tl = get_tl()
    username = utils.clear_username(request.id)

    try:
        entity = await tl.get_user(username, return_with_full=False)
    except Exception as e:
        try:
            entity = await tl.get_chat(username, return_with_full=False)
        except Exception as e:
            raise _error(e)

    return {
        'version': API_VERSION,
        'result': entity.id
    }

@router.post('/get_username')
async def get_username(request: RequestId) -> ResultStr:
    """
    Instead of a entity's ID, returns only their username.
    """
    tl = get_tl()
    id = request.id

    try:
        entity = await tl.get_user(id, return_with_full=False)
    except Exception as e:
        try:
            entity = await tl.get_chat(utils.shifted_cid(id), return_with_full=False)
        except Exception as e:
            raise _error(e)

    return {
        'version': API_VERSION,
        'result': entity.username
    }

@router.post('/get_usernames')
async def get_usernames(request: RequestIdUnion) -> ResultListStr:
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