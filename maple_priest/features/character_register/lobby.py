"""로비 채널의 캐릭터 등록 안내 메시지 관리.

안내 메시지는 하나만 두고 계속 유지한다. 내용이 바뀌면 다시 올리지 않고 임베드만 수정한다.
"""

import logging

import discord

from .ui.guide import REGISTER_BUTTON_ID, RegisterView, build_guide_embed

log = logging.getLogger(__name__)

HISTORY_LIMIT = 100  # 기존 안내 메시지를 찾을 때 살펴볼 최근 메시지 수


def _is_guide_message(message: discord.Message, bot_user: discord.abc.User) -> bool:
    if message.author.id != bot_user.id:
        return False
    return any(
        getattr(child, "custom_id", None) == REGISTER_BUTTON_ID
        for row in message.components
        for child in getattr(row, "children", [])
    )


async def find_guide_messages(channel: discord.TextChannel, bot_user: discord.abc.User) -> list[discord.Message]:
    """최신순."""
    return [m async for m in channel.history(limit=HISTORY_LIMIT) if _is_guide_message(m, bot_user)]


async def ensure_guide_message(channel: discord.TextChannel, bot_user: discord.abc.User) -> discord.Message:
    """안내 메시지가 있으면 임베드만 최신 내용으로 고치고, 없을 때만 새로 올린다."""
    existing = await find_guide_messages(channel, bot_user)
    if not existing:
        message = await channel.send(embed=build_guide_embed(), view=RegisterView())
        log.info("로비(#%s)에 안내 메시지 게시", channel.name)
        return message

    # 혹시 여러 개가 있으면 가장 오래된(처음 올린) 것만 남긴다.
    *duplicates, original = existing
    for message in duplicates:
        await message.delete()
        log.info("로비(#%s)의 중복 안내 메시지 삭제", channel.name)

    embed = build_guide_embed()
    if not original.embeds or original.embeds[0].to_dict() != embed.to_dict():
        await original.edit(embed=embed, view=RegisterView())
        log.info("로비(#%s) 안내 메시지 임베드 수정", channel.name)
    return original
