from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon.types import User

from fastapi import APIRouter, HTTPException

from typedefs import (
    ResultBool, ResultInt,
    ResultAiogramUser
)
from singleton import get_th
import utils
import cache


router: APIRouter = APIRouter()


def _validate_username(username: str) -> None:
    if not utils.validate_username(username):
        raise HTTPException(status_code=400, detail={'error': {'code': 400, 'message': 'Invalid username'}})

def _is_result_error(user: User) -> None:
    if utils.is_result_error(user):
        raise HTTPException(status_code=user['error']['code'], detail=user)


@router.get('/')
def ping_server() -> ResultBool:
    """
    Проверить работоспособность API.
    """
    return {
        'result': True
    }

@router.get('/user/{username}/aiogram')
async def get_user_aiogram(username: str) -> ResultAiogramUser:
    """
    Возвращает данные пользователя так, чтобы их сразу можно было распокавать в объект пользователя (:code:`types.User`) в aiogram.

    https://docs.aiogram.dev/en/latest/api/types/user.html
    """
    username = utils.clear_username(username)
    _validate_username(username)

    user = await cache.telethon_handlers.get_user_by_username(username)
    _is_result_error(user)

    return {
        'id': user.id,
        'is_bot': user.bot,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'username': user.username,
        'language_code': user.lang_code,
        'is_premium': user.premium
    }

@router.get('/user/{username}/id')
async def get_user_id(username: str) -> ResultInt:
    """
    Взамен username'а человека, возвращает только его UID.
    """
    username = utils.clear_username(username)
    _validate_username(username)

    user = await cache.telethon_handlers.get_user_by_username(username)
    _is_result_error(user)

    return {
        'result': user.id
    }