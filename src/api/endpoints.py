from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from telethon.types import User, TypeUserStatus

from fastapi import APIRouter, HTTPException

from typedefs import UserId, UserUsername, UserIdOrUsername
from models import (
    ResultInt, ResultStr, ResultBool,
    ResultUser, ResultUserAiogram,
    ResultUsernames
)
import utils
import cache


router: APIRouter = APIRouter()


def _filter_uid(uid: UserIdOrUsername) -> UserIdOrUsername:
    uid = str(utils.clear_uid(uid))

    if uid.isdigit(): return int(uid)
    else:
        if not utils.validate_username(uid):
            raise HTTPException(status_code=400, detail={'error': {'code': 400, 'message': 'Invalid username'}})
        return uid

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


@router.get('/user/{uid}')
async def get_user(uid: UserIdOrUsername) -> ResultUser:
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
    uid = _filter_uid(uid)

    user: User = await cache.telethon_handlers.get_user(uid)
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
        'color': user.color.colors if user.color else None,
        'profile_color': user.profile_color.color if user.profile_color else None,
        'bot_active_users': user.bot_active_users,
        'bot_verification_icon': user.bot_verification_icon,
        'send_paid_messages_stars': user.send_paid_messages_stars,
        'linked_community_id': user.linked_community_id,
    }

@router.get('/user/{uid}/aiogram')
async def get_user_aiogram(uid: UserIdOrUsername) -> ResultUserAiogram:
    """
    Возвращает данные пользователя так, чтобы их сразу можно было распокавать в объект пользователя (:code:`types.User`) в aiogram.

    https://docs.aiogram.dev/en/latest/api/types/user.html

    Некоторые поля для ботов можно получить только через метод :code:`getMe`,
    поэтому здесь они всегда будут :code:`None`.
    """
    uid = _filter_uid(uid)

    user: User = await cache.telethon_handlers.get_user(uid)
    _is_result_error(user)

    return {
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


@router.get('/user/{username}/id')
async def get_user_id(username: UserUsername) -> ResultInt:
    """
    Взамен username'а человека, возвращает только его UID.
    """
    username = _filter_uid(username)

    user: User = await cache.telethon_handlers.get_user(username)
    _is_result_error(user)

    return {
        'result': user.id
    }

@router.get('/user/{id}/username')
async def get_user_username(id: UserId) -> ResultStr:
    """
    Взамен ID человека, возвращает только его username.
    """
    id = _filter_uid(id)

    user: User = await cache.telethon_handlers.get_user(id)
    _is_result_error(user)

    if user.username:
        return {
            'result': user.username
        }
    elif user.usernames:
        return {
            'result': user.usernames[0].username
        }
    raise HTTPException(status_code=404, detail={'error': {'code': 404, 'message': f'User \'{id}\' doesn\'t have a username or usernames'}})

@router.get('/user/{uid}/usernames')
async def get_user_usernames(uid: UserIdOrUsername) -> ResultUsernames:
    """
    Взамен ID или username человека, возвращает только все его username.
    """
    uid = _filter_uid(uid)

    user: User = await cache.telethon_handlers.get_user(uid)
    _is_result_error(user)

    if user.usernames:
        return {
            'result': [uname.username for uname in user.usernames]
        }
    elif user.username:
        return {
            'result': [user.username]
        }
    raise HTTPException(status_code=404, detail={'error': {'code': 404, 'message': f'User \'{uid}\' doesn\'t have username or usernames'}})