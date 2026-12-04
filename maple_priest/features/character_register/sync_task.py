"""봇이 켜질 때 한 번, 그 뒤 1시간마다 캐릭터 카테고리/채널 이름을 규칙에 맞게 고치는 반복 작업."""

import logging

import discord
from discord.ext import commands, tasks

from .sync import sync_guild

log = logging.getLogger(__name__)

SYNC_INTERVAL_HOURS = 1


class ChannelNameSync(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    async def cog_load(self) -> None:
        self.sync_names.start()

    async def cog_unload(self) -> None:
        self.sync_names.cancel()

    def _guilds(self) -> list[discord.Guild]:
        guild_id = self.bot.config.guild_id
        if guild_id:
            guild = self.bot.get_guild(guild_id)
            return [guild] if guild else []
        return list(self.bot.guilds)

    @tasks.loop(hours=SYNC_INTERVAL_HOURS)
    async def sync_names(self) -> None:
        for guild in self._guilds():
            try:
                report = await sync_guild(guild, self.bot.characters)
            except Exception:
                log.exception("캐릭터 채널 이름 확인 중 오류 (%s)", guild.name)
                continue
            log.info("캐릭터 채널 이름 확인 (%s): %s", guild.name, report.summary())
            for reason in report.skipped:
                log.warning("  건너뜀: %s", reason)

    @sync_names.before_loop
    async def _wait_until_ready(self) -> None:
        # 첫 실행은 봇이 준비되자마자 (= 봇이 켜질 때), 그 뒤로 1시간마다
        await self.bot.wait_until_ready()
