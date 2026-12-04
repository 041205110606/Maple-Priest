"""채널에 봇 메시지를 하나만 두고 계속 유지하기 (로비 안내, 사용 방법 안내 등).

- 메시지가 없을 때만 새로 올린다.
- 이미 있으면 다시 올리지 않고, 내용이 바뀌었을 때만 임베드(와 버튼)를 수정한다.
- 여러 개가 있으면 처음 올린 것 하나만 남기고 지운다.
무엇을 했는지는 EnsureResult 로 돌려준다 (관리자 채널 기록에 쓰임).
"""

import logging
from collections.abc import Callable
from dataclasses import dataclass

import discord

log = logging.getLogger(__name__)

HISTORY_LIMIT = 100  # 기존 메시지를 찾을 때 살펴볼 최근 메시지 수

MessageMatcher = Callable[[discord.Message], bool]


def has_button(custom_id: str) -> MessageMatcher:
    """custom_id 가 같은 버튼이 달린 메시지인지 확인하는 함수를 만든다."""

    def match(message: discord.Message) -> bool:
        return any(
            getattr(child, "custom_id", None) == custom_id
            for row in message.components
            for child in getattr(row, "children", [])
        )

    return match


def same_embed(message: discord.Message, embed: discord.Embed) -> bool:
    return bool(message.embeds) and message.embeds[0].to_dict() == embed.to_dict()


@dataclass
class EnsureResult:
    message: discord.Message
    posted: bool = False   # 메시지가 없어서 새로 올림
    edited: bool = False   # 내용이 바뀌어 임베드 수정
    deleted: int = 0       # 지운 중복 메시지 수

    @property
    def changed(self) -> bool:
        return self.posted or self.edited or self.deleted > 0

    def describe(self, label: str) -> list[str]:
        """사람이 읽을 변경 내용 (바뀐 것이 없으면 빈 목록)."""
        lines = []
        if self.posted:
            lines.append(f"{label} 메시지를 새로 올림")
        if self.edited:
            lines.append(f"{label} 임베드를 최신 내용으로 수정")
        if self.deleted:
            lines.append(f"중복된 {label} 메시지 {self.deleted}개 삭제")
        return lines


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
) -> EnsureResult:
    extra = {"view": view} if view is not None else {}
    existing = await find_bot_messages(channel, bot_user, match)
    if not existing:
        message = await channel.send(embed=embed, **extra)
        log.info("#%s 에 %s 게시", channel.name, label)
        return EnsureResult(message, posted=True)

    *duplicates, original = existing  # 최신순이므로 마지막이 처음 올린 메시지
    result = EnsureResult(original)
    for message in duplicates:
        await message.delete()
        result.deleted += 1
        log.info("#%s 의 중복 %s 삭제", channel.name, label)

    if not same_embed(original, embed):
        await original.edit(embed=embed, **extra)
        result.edited = True
        log.info("#%s 의 %s 임베드 수정", channel.name, label)
    return result
