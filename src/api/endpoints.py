from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon.types import User, TypeUserStatus

from fastapi import APIRouter, HTTPException

from typedefs import (
    ResultBool, ResultInt,
    ResultUser, ResultAiogramUser
)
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

@router.get('/user/{username}')
async def get_user(username: str) -> ResultUser:
    """
    Возвращает все стандартные данные пользователя.

    Некоторые поля пришлось упростить, чтобы их можно было передать в JSON:
    * photo
    * status
    * restriction_reason
    * emoji_status
    * usernames
    * stories_max_id
    * color
    * profile_color
    """
    username = utils.clear_username(username)
    _validate_username(username)

    user: User = await cache.telethon_handlers.get_user_by_username(username)
    _is_result_error(user)

    def _convert_status(status: TypeUserStatus) -> dict:
        """
        Конвертация статуса активности (онлайн, оффлайн, и т.д.) в словарь.
        """
        if hasattr(status, 'expires'):
            return {'type': 'online', 'expires': status.expires.timestamp()}
        elif hasattr(status, 'was_online'):
            return {'type': 'offline', 'was_online': status.was_online.timestamp()}
        elif hasattr(status, 'by_me'):
            # Recent, LastWeek, LastMonth
            return {'type': 'hidden', 'by_me': status.by_me}
        else:
            return {'type': 'empty'}

    return {
        'id': user.id,
        'is_self': user.is_self,
        'contact': user.contact,
        'mutual_contact': user.mutual_contact,
        'deleted': user.deleted,
        'bot': user.bot,
        'bot_chat_history': user.bot_chat_history,
        'bot_nochats': user.bot_nochats,
        'verified': user.verified,
        'restricted': user.restricted,
        'min': user.min,
        'bot_inline_geo': user.bot_inline_geo,
        'support': user.support,
        'scam': user.scam,
        'apply_min_photo': user.apply_min_photo,
        'fake': user.fake,
        'bot_attach_menu': user.bot_attach_menu,
        'premium': user.premium,
        'attach_menu_enabled': user.attach_menu_enabled,
        'bot_can_edit': user.bot_can_edit,
        'close_friend': user.close_friend,
        'stories_hidden': user.stories_hidden,
        'stories_unavailable': user.stories_unavailable,
        'contact_require_premium': user.contact_require_premium,
        'bot_business': user.bot_business,
        'bot_has_main_app': user.bot_has_main_app,
        'bot_forum_view': user.bot_forum_view,
        'bot_forum_can_manage_topics': user.bot_forum_can_manage_topics,
        'bot_can_manage_bots': user.bot_can_manage_bots,
        'bot_guestchat': user.bot_guestchat,
        'bot_guard': user.bot_guard,
        'access_hash': user.access_hash,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'username': user.username,
        'phone': user.phone,
        'photo': user.photo.photo_id if user.photo else None,
        'status': _convert_status(user.status) if user.status else None,
        'bot_info_version': user.bot_info_version,
        'restriction_reason': [r.reason for r in user.restriction_reason] if user.restriction_reason else None,
        'bot_inline_placeholder': user.bot_inline_placeholder,
        'lang_code': user.lang_code,
        'emoji_status': user.emoji_status.document_id if user.emoji_status else None,
        'usernames': [u.username for u in user.usernames] if user.usernames else None,
        'stories_max_id': user.stories_max_id.story_id if user.stories_max_id else None,
        'color': user.color.color if user.color else None,
        'profile_color': user.profile_color.color if user.profile_color else None,
        'bot_active_users': user.bot_active_users,
        'bot_verification_icon': user.bot_verification_icon,
        'send_paid_messages_stars': user.send_paid_messages_stars,
        'linked_community_id': user.linked_community_id,
    }

@router.get('/user/{username}/aiogram')
async def get_user_aiogram(username: str) -> ResultAiogramUser:
    """
    Возвращает данные пользователя так, чтобы их сразу можно было распокавать в объект пользователя (:code:`types.User`) в aiogram.

    https://docs.aiogram.dev/en/latest/api/types/user.html
    """
    username = utils.clear_username(username)
    _validate_username(username)

    user: User = await cache.telethon_handlers.get_user_by_username(username)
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

    user: User = await cache.telethon_handlers.get_user_by_username(username)
    _is_result_error(user)

    return {
        'result': user.id
    }