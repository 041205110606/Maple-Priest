"""로비 채널의 캐릭터 등록 안내 메시지 관리.

안내 메시지는 하나만 두고 계속 유지한다. 내용이 바뀌면 다시 올리지 않고 임베드만 수정한다.
"""

import discord

from ...core.single_message import ensure_single_message, find_bot_messages
from .ui.guide import REGISTER_BUTTON_ID, RegisterView, build_guide_embed


def _is_guide_message(message: discord.Message) -> bool:
    """"캐릭터 등록" 버튼이 달린 메시지."""
    return any(
        getattr(child, "custom_id", None) == REGISTER_BUTTON_ID
        for row in message.components
        for child in getattr(row, "children", [])
    )


async def find_guide_messages(channel: discord.TextChannel, bot_user: discord.abc.User) -> list[discord.Message]:
    return await find_bot_messages(channel, bot_user, _is_guide_message)


async def ensure_guide_message(channel: discord.TextChannel, bot_user: discord.abc.User) -> discord.Message:
    return await ensure_single_message(
        channel, bot_user, build_guide_embed(), view=RegisterView(), match=_is_guide_message, label="캐릭터 등록 안내"
    )
