from __future__ import annotations

from fastapi import APIRouter, HTTPException

from typedefs import (
    ResultBool, ResultInt,
    ResultAiogramUser
)
from utils import clear_username, is_result_error
from singleton import get_th


router: APIRouter = APIRouter()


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
    th = get_th()
    username = clear_username(username)

    user = await th.get_user_by_username(username)

    if is_result_error(user):
        raise HTTPException(status_code=user['error']['code'], detail=user)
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
    th = get_th()
    username = clear_username(username)

    user = await th.get_user_by_username(username)

    if is_result_error(user):
        raise HTTPException(status_code=user['error']['code'], detail=user)
    return {
        'result': user.id
    }