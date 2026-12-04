"""채널에 봇 메시지를 하나만 두고 계속 유지하기 (로비 안내, 사용 방법 안내 등).

- 메시지가 없을 때만 새로 올린다.
- 이미 있으면 다시 올리지 않고, 내용이 바뀌었을 때만 임베드(와 버튼)를 수정한다.
- 여러 개가 있으면 처음 올린 것 하나만 남기고 지운다.
"""

import logging
from collections.abc import Callable

import discord

log = logging.getLogger(__name__)

HISTORY_LIMIT = 100  # 기존 메시지를 찾을 때 살펴볼 최근 메시지 수

MessageMatcher = Callable[[discord.Message], bool]


async def find_bot_messages(
    channel: discord.TextChannel, bot_user: discord.abc.User, match: MessageMatcher | None = None
) -> list[discord.Message]:
    """봇이 올린 메시지 중 match 에 맞는 것 (최신순)."""
    return [
        m async for m in channel.history(limit=HISTORY_LIMIT)
        if m.author.id == bot_user.id and (match is None or match(m))
    ]


async def ensure_single_message(
    channel: discord.TextChannel,
    bot_user: discord.abc.User,
    embed: discord.Embed,
    *,
    view: discord.ui.View | None = None,
    match: MessageMatcher | None = None,
    label: str = "안내 메시지",
) -> discord.Message:
    extra = {"view": view} if view is not None else {}
    existing = await find_bot_messages(channel, bot_user, match)
    if not existing:
        message = await channel.send(embed=embed, **extra)
        log.info("#%s 에 %s 게시", channel.name, label)
        return message

    *duplicates, original = existing  # 최신순이므로 마지막이 처음 올린 메시지
    for message in duplicates:
        await message.delete()
        log.info("#%s 의 중복 %s 삭제", channel.name, label)

    if not original.embeds or original.embeds[0].to_dict() != embed.to_dict():
        await original.edit(embed=embed, **extra)
        log.info("#%s 의 %s 임베드 수정", channel.name, label)
    return original
