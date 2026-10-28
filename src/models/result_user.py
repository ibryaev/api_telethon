from __future__ import annotations
from typing import TypedDict, NotRequired


class _Status(TypedDict):
    type: str
    expires: NotRequired[float]
    was_online: NotRequired[float]
    by_me: NotRequired[bool]

class ResultUser(TypedDict):
    id: int
    is_self: bool | None
    contact: bool | None
    mutual_contact: bool | None
    deleted: bool | None
    bot: bool | None
    bot_chat_history: bool | None
    bot_nochats: bool | None
    verified: bool | None
    restricted: bool | None
    min: bool | None
    bot_inline_geo: bool | None
    support: bool | None
    scam: bool | None
    apply_min_photo: bool | None
    fake: bool | None
    bot_attach_menu: bool | None
    premium: bool | None
    attach_menu_enabled: bool | None
    bot_can_edit: bool | None
    close_friend: bool | None
    stories_hidden: bool | None
    stories_unavailable: bool | None
    contact_require_premium: bool | None
    bot_business: bool | None
    bot_has_main_app: bool | None
    bot_forum_view: bool | None
    bot_forum_can_manage_topics: bool | None
    bot_can_manage_bots: bool | None
    bot_guestchat: bool | None
    bot_guard: bool | None
    access_hash: int | None
    first_name: str | None
    last_name: str | None
    username: str | None
    phone: str | None
    photo: int | None
    status: _Status | None
    bot_info_version: int | None
    restriction_reason: list[str] | None
    bot_inline_placeholder: str | None
    lang_code: str | None
    emoji_status: int | None
    usernames: list[str] | None
    stories_max_id: int | None
    color: list[int] | None
    profile_color: int | None
    bot_active_users: int | None
    bot_verification_icon: int | None
    send_paid_messages_stars: int | None
    linked_community_id: int | None