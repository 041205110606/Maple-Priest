"""이미 만들어진 캐릭터 카테고리/채널을 현재 이름 규칙(naming.py)에 맞게 고친다.

- 이름이 규칙과 다를 때만 바꾼다 (디스코드는 채널 이름 변경을 채널당 10분에 2번으로 제한한다).
- 등록한 사람이 서버를 나갔거나, 카테고리/채널이 지워졌으면 건너뛰고 기록만 남긴다.
"""

import logging
from dataclasses import dataclass, field

import discord

from ...storage import Character, CharacterRepository
from .naming import INFO_CHANNEL_NAME, category_name

log = logging.getLogger(__name__)

REASON = "캐릭터 채널 이름 규칙 소급 적용"


@dataclass
class SyncReport:
    checked: int = 0
    renamed: list[str] = field(default_factory=list)   # "이전 이름 → 새 이름"
    skipped: list[str] = field(default_factory=list)   # 건너뛴 이유

    def summary(self) -> str:
        return f"확인 {self.checked}개, 이름 변경 {len(self.renamed)}건, 건너뜀 {len(self.skipped)}건"


async def _member(guild: discord.Guild, user_id: int) -> discord.Member | None:
    member = guild.get_member(user_id)
    if member is not None:
        return member
    try:
        return await guild.fetch_member(user_id)
    except discord.NotFound:
        return None


async def _rename(channel: discord.abc.GuildChannel, name: str, report: SyncReport) -> None:
    if channel.name == name:
        return
    old = channel.name
    try:
        await channel.edit(name=name, reason=REASON)
    except discord.HTTPException as e:
        report.skipped.append(f"{old}: 이름 변경 실패 ({e.status})")
        log.warning("이름 변경 실패 %s → %s: %s", old, name, e)
        return
    report.renamed.append(f"{old} → {name}")
    log.info("이름 규칙 적용: %s → %s", old, name)


async def sync_character(guild: discord.Guild, character: Character, report: SyncReport) -> None:
    report.checked += 1
    label = f"{character.character_name} (user {character.user_id})"

    member = await _member(guild, character.user_id)
    if member is None:
        report.skipped.append(f"{label}: 등록한 사용자가 서버에 없음")
        return

    category = guild.get_channel(character.category_id)
    if isinstance(category, discord.CategoryChannel):
        await _rename(category, category_name(member, character.character_name), report)
    else:
        report.skipped.append(f"{label}: 카테고리가 없음")

    info_channel = guild.get_channel(character.info_channel_id)
    if isinstance(info_channel, discord.TextChannel):
        await _rename(info_channel, INFO_CHANNEL_NAME, report)
    else:
        report.skipped.append(f"{label}: 정보 채널이 없음")


async def sync_guild(guild: discord.Guild, characters: CharacterRepository) -> SyncReport:
    report = SyncReport()
    for character in characters.list_by_guild(guild.id):
        await sync_character(guild, character, report)
    return report
