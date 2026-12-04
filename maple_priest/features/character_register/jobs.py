"""자동 업데이트 작업 (봇 시작 시 + 1시간마다 + 관리자 채널 업데이트 버튼, core/maintenance.py).

- 로비 안내: 캐릭터 등록 안내 메시지를 최신 내용으로 유지
- 채널/카테고리 이름: 기존 캐릭터 카테고리/채널에 이름 규칙 소급 적용
"""

import discord

from ...core.channels import get_text_channel
from ...core.maintenance import JobResult
from .lobby import LABEL, ensure_guide_message
from .sync import SyncReport, sync_guild


async def lobby_guide_job(bot) -> JobResult:
    channel_id = bot.config.lobby_channel_id
    if not channel_id:
        return JobResult(summary="LOBBY_CHANNEL_ID 가 설정되지 않아 건너뜀")
    channel = get_text_channel(bot, channel_id, "로비")
    result = await ensure_guide_message(channel, bot.user)
    return JobResult(changes=result.describe(LABEL), summary="변경 있음" if result.changed else "최신 상태")


def _guilds(bot) -> list[discord.Guild]:
    if bot.config.guild_id:
        guild = bot.get_guild(bot.config.guild_id)
        return [guild] if guild else []
    return list(bot.guilds)


async def channel_names_job(bot) -> JobResult:
    total = SyncReport()
    for guild in _guilds(bot):
        report = await sync_guild(guild, bot.characters)
        total.checked += report.checked
        total.renamed += report.renamed
        total.skipped += report.skipped
    return JobResult(changes=total.renamed, summary=total.summary(), notes=total.skipped)
