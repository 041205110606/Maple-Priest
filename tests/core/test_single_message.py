"""채널에 봇 메시지 하나만 유지하기."""

import asyncio
from unittest.mock import AsyncMock, MagicMock

import discord

from maple_priest.core.single_message import ensure_single_message

BOT_ID = 1


def _message(author_id: int, embed: discord.Embed | None) -> MagicMock:
    message = MagicMock(spec=discord.Message)
    message.author.id = author_id
    message.embeds = [embed] if embed else []
    message.components = []
    message.edit = AsyncMock()
    message.delete = AsyncMock()
    return message


def _channel(messages_newest_first: list) -> MagicMock:
    channel = MagicMock(spec=discord.TextChannel)
    channel.name = "test"

    async def history(limit):
        for m in messages_newest_first:
            yield m

    channel.history = history
    channel.send = AsyncMock(return_value=_message(BOT_ID, None))
    return channel


def _bot():
    user = MagicMock()
    user.id = BOT_ID
    return user


def _embed(text: str) -> discord.Embed:
    return discord.Embed(title="안내", description=text)


def test_posts_when_missing():
    channel = _channel([_message(99, None)])  # 다른 사람 메시지만 있음
    result = asyncio.run(ensure_single_message(channel, _bot(), _embed("a")))
    assert result.posted
    channel.send.assert_awaited_once()


def test_keeps_message_when_unchanged():
    existing = _message(BOT_ID, _embed("a"))
    channel = _channel([existing])
    result = asyncio.run(ensure_single_message(channel, _bot(), _embed("a")))
    assert result.message is existing and not result.changed
    assert result.describe("안내") == []
    existing.edit.assert_not_awaited()
    channel.send.assert_not_awaited()


def test_edits_only_embed_when_changed():
    existing = _message(BOT_ID, _embed("old"))
    channel = _channel([existing])
    result = asyncio.run(ensure_single_message(channel, _bot(), _embed("new")))
    assert result.edited and result.describe("안내") == ["안내 임베드를 최신 내용으로 수정"]
    existing.edit.assert_awaited_once()
    assert existing.edit.call_args.kwargs["embed"].description == "new"
    channel.send.assert_not_awaited()


def test_keeps_first_message_and_deletes_duplicates():
    first, second = _message(BOT_ID, _embed("a")), _message(BOT_ID, _embed("a"))
    channel = _channel([second, first])  # 최신순
    result = asyncio.run(ensure_single_message(channel, _bot(), _embed("a")))
    assert result.message is first and result.deleted == 1
    second.delete.assert_awaited_once()
    first.delete.assert_not_awaited()


def test_match_filters_messages():
    other_bot_message = _message(BOT_ID, _embed("x"))
    channel = _channel([other_bot_message])
    asyncio.run(ensure_single_message(channel, _bot(), _embed("a"), match=lambda m: False))
    channel.send.assert_awaited_once()
    other_bot_message.delete.assert_not_awaited()
