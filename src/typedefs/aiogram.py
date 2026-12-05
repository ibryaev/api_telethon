from __future__ import annotations
from typing import TYPE_CHECKING, TypedDict

if TYPE_CHECKING:
    from .users import UserId, UserUsername
    from .chats import ChatId, ChatUsername

from enums import ChatType


class UserAiogram(TypedDict):
    id: UserId
    is_bot: bool
    first_name: str
    last_name: str | None
    username: UserUsername | None
    language_code: str | None
    is_premium: bool | None
    added_to_attachment_menu: bool | None
    # Depricated
    # can_join_groups: bool | None
    # can_read_all_group_messages: bool | None
    # supports_guest_queries: bool | None
    # supports_inline_queries: bool | None
    # can_connect_to_business: bool | None
    # has_main_web_app: bool | None
    # has_topics_enabled: bool | None
    # allows_users_to_create_topics: bool | None
    # can_manage_bots: bool | None
    # supports_join_request_queries: bool | None

class ChatAiogram(TypedDict):
    id: ChatId
    type: ChatType
    title: str | None
    username: ChatUsername | None
    first_name: str | None
    last_name: str | None
    is_forum: bool | None
    is_direct_messages: bool | None