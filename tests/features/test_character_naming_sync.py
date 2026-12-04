"""캐릭터 카테고리/채널 이름 규칙과 소급 적용."""

import asyncio
from unittest.mock import AsyncMock, MagicMock

import discord

from maple_priest.features.character_register.naming import INFO_CHANNEL_NAME, category_name
from maple_priest.features.character_register.sync import sync_guild
from maple_priest.storage import CharacterRepository, connect


def _member(user_id: int, display_name: str) -> MagicMock:
    member = MagicMock(spec=discord.Member)
    member.id = user_id
    member.display_name = display_name
    return member


def _channel(cls, channel_id: int, name: str) -> MagicMock:
    channel = MagicMock(spec=cls)
    channel.id = channel_id
    channel.name = name

    async def edit(*, name, reason):
        channel.name = name

    channel.edit = AsyncMock(side_effect=edit)
    return channel


def _guild(members: dict[int, MagicMock], channels: dict[int, MagicMock]) -> MagicMock:
    guild = MagicMock(spec=discord.Guild)
    guild.id = 1
    guild.get_member = MagicMock(side_effect=lambda uid: None)  # 캐시가 비어 있어도 fetch 로 찾는다

    async def fetch_member(uid):
        if uid not in members:
            raise discord.NotFound(MagicMock(status=404), "Unknown Member")
        return members[uid]

    guild.fetch_member = AsyncMock(side_effect=fetch_member)
    guild.get_channel = MagicMock(side_effect=channels.get)
    return guild


def _repo(tmp_path, rows) -> CharacterRepository:
    repo = CharacterRepository(connect(tmp_path / "test.db"))
    for i, (user_id, name, category_id, channel_id) in enumerate(rows):
        repo.add(guild_id=1, user_id=user_id, character_name=name, ocid=f"ocid-{i}", api_key="k",
                 category_id=category_id, info_channel_id=channel_id)
    return repo


def test_category_name_uses_server_display_name():
    assert category_name(_member(1, "주황버섯"), "사제") == "주황버섯-사제"
    assert len(category_name(_member(1, "가" * 200), "사제")) == 100


def test_info_channel_name():
    assert INFO_CHANNEL_NAME == "캐릭터-정보"


def test_sync_renames_old_names(tmp_path):
    # 예전 규칙으로 만든 이름: "아이디-캐릭터명", "캐릭터명-정보"
    category = _channel(discord.CategoryChannel, 10, "watameito-사제")
    info = _channel(discord.TextChannel, 11, "사제-정보")
    guild = _guild({99: _member(99, "주황버섯")}, {10: category, 11: info})

    report = asyncio.run(sync_guild(guild, _repo(tmp_path, [(99, "사제", 10, 11)])))

    assert category.name == "주황버섯-사제"
    assert info.name == "캐릭터-정보"
    assert report.checked == 1 and len(report.renamed) == 2 and not report.skipped


def test_sync_does_nothing_when_names_already_match(tmp_path):
    category = _channel(discord.CategoryChannel, 10, "주황버섯-사제")
    info = _channel(discord.TextChannel, 11, "캐릭터-정보")
    guild = _guild({99: _member(99, "주황버섯")}, {10: category, 11: info})

    report = asyncio.run(sync_guild(guild, _repo(tmp_path, [(99, "사제", 10, 11)])))

    category.edit.assert_not_awaited()
    info.edit.assert_not_awaited()
    assert report.renamed == []


def test_sync_follows_nickname_change(tmp_path):
    category = _channel(discord.CategoryChannel, 10, "주황버섯-사제")
    info = _channel(discord.TextChannel, 11, "캐릭터-정보")
    guild = _guild({99: _member(99, "파란버섯")}, {10: category, 11: info})

    asyncio.run(sync_guild(guild, _repo(tmp_path, [(99, "사제", 10, 11)])))

    assert category.name == "파란버섯-사제"
    info.edit.assert_not_awaited()


def test_sync_skips_left_member_and_missing_channels(tmp_path):
    kept = _channel(discord.CategoryChannel, 20, "old-부캐")
    guild = _guild({77: _member(77, "슬라임")}, {20: kept})  # 99 는 서버를 나감, 77 의 정보 채널은 지워짐
    repo = _repo(tmp_path, [(99, "사제", 10, 11), (77, "부캐", 20, 21)])

    report = asyncio.run(sync_guild(guild, repo))

    assert report.checked == 2
    assert kept.name == "슬라임-부캐"
    assert any("서버에 없음" in s for s in report.skipped)
    assert any("정보 채널이 없음" in s for s in report.skipped)


def test_sync_continues_after_rename_failure(tmp_path):
    category = _channel(discord.CategoryChannel, 10, "old-사제")
    category.edit = AsyncMock(side_effect=discord.HTTPException(MagicMock(status=429), "rate limited"))
    info = _channel(discord.TextChannel, 11, "사제-정보")
    guild = _guild({99: _member(99, "주황버섯")}, {10: category, 11: info})

    report = asyncio.run(sync_guild(guild, _repo(tmp_path, [(99, "사제", 10, 11)])))

    assert info.name == "캐릭터-정보"  # 카테고리 실패와 상관없이 채널은 고친다
    assert any("이름 변경 실패" in s for s in report.skipped)
