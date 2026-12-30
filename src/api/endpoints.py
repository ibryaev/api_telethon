from __future__ import annotations
from typing import overload, TYPE_CHECKING

if TYPE_CHECKING:
    from typedefs import (
        Username,
        UserIdUnion, ChatIdUnion
    )

from fastapi import APIRouter, HTTPException

from config import API_VERSION, API_TITLE, API_DESCRIPTION, API_GIT_REMOTE_URL
from singleton import get_th
from models import api_requests
from typedefs import api_results
from typedefs import (
    UserUsername,
    ChatId, ChatUsername
)
from enums import SupportedIntegrations
from errors import ApiTelethonBaseError, ApiTelethonExpectationError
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
def ping_server() -> api_results.ResultDictPing:
    """
    Get API hosting info.
    """
    return api_results.ResultDictPing(
        version=API_VERSION,
        result={
            'title': API_TITLE,
            'description': API_DESCRIPTION,
            'git_remote_url': API_GIT_REMOTE_URL,
            'version': API_VERSION
        }
    )

@router.get('/integrations')
def supported_integrations() -> api_results.ResultListStr:
    """
    Get list of supported integrations.
    """
    return api_results.ResultListStr(
        version=API_VERSION,
        result=[v for v in SupportedIntegrations]
    )


@router.post('/get_user')
async def get_user(request: api_requests.RequestGetUserOrChat) -> api_results.ResultDict:
    """
    Find user by his ID or username. Can return telethon user object or aiogram user object, depending on :data:`RequestGetEntity.integration`.
    """
    try:
        th = get_th()
        uid: UserIdUnion = request.id

        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await th.get_user(uid, return_with_full=False)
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
async def get_chat(request: api_requests.RequestGetUserOrChat) -> api_results.ResultDict:
    """
    Find supergroup by his ID or username. Can return telethon channel object or aiogram chat object, depending on :data:`RequestGetEntity.integration`.
    """
    try:
        th = get_th()
        cid: ChatIdUnion = request.id

        if isinstance(cid, ChatUsername):
            cid = utils.clear_username(cid)
        elif isinstance(cid, ChatId):
            cid = utils.shifted_cid(cid)

        chat = await th.get_chat(cid, return_with_full=False)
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
async def get_id(request: api_requests.RequestUsername) -> api_results.ResultInt:
    """
    Instead of a entity's username, returns only their ID.
    """
    th = get_th()
    username = utils.clear_username(request.id)

    try:
        try:
            entity = await th.get_user(username, return_with_full=False)
        except ApiTelethonExpectationError:
            entity = await th.get_chat(username, return_with_full=False)
    except Exception as e:
        raise _error(e)
    else:
        return {
            'version': API_VERSION,
            'result': entity.id
        }

@router.post('/get_username')
async def get_username(request: api_requests.RequestId) -> api_results.ResultStr | api_results.ResultNone:
    """
    Instead of a entity's ID, returns only their username.
    """
    th = get_th()
    id = request.id
    is_chat_id: bool = False

    if str(id).startswith('-100'):
        id = utils.shifted_cid(id)
        is_chat_id = True

    try:
        if is_chat_id:
            entity = await th.get_chat(id, return_with_full=False)
        else:
            try:
                entity = await th.get_user(id, return_with_full=False)
            except ApiTelethonExpectationError:
                entity = await th.get_chat(utils.shifted_cid(id), return_with_full=False)
    except Exception as e:
        raise _error(e)
    else:
        return { # type: ignore[return-value]
            'version': API_VERSION,
            'result': utils.extract_username(entity)
        }

@router.post('/get_usernames')
async def get_usernames(request: api_requests.RequestIdUnion) -> api_results.ResultListStr | api_results.ResultNone:
    """
    Instead of a user's ID or username, returns only their usernames.
    """
    try:
        th = get_th()
        uid = request.id

        if isinstance(uid, UserUsername):
            uid = utils.clear_username(uid)

        user = await th.get_user(uid, return_with_full=False)
        result: list[Username] | None = None

        if user.usernames:
            result = [username.username for username in user.usernames]
        elif user.username:
            result = [user.username]
    except Exception as e:
        raise _error(e)
    else:
        return { # type: ignore[return-value]
            'version': API_VERSION,
            'result': result
        }