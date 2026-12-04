"""봇이 켜질 때 사용 방법 안내 메시지를 확인하는 리스너."""

import logging

import discord
from discord.ext import commands

from ...core.single_message import ensure_single_message
from .content import build_usage_embed

log = logging.getLogger(__name__)


class UsageGuide(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._checked = False

    @commands.Cog.listener()
    async def on_ready(self) -> None:
        # on_ready 는 재연결 때마다 다시 불리므로 처음 한 번만 확인한다.
        if self._checked:
            return
        self._checked = True

        channel_id = self.bot.config.usage_channel_id
        if not channel_id:
            log.warning("USAGE_CHANNEL_ID 가 설정되지 않아 사용 방법 안내를 올리지 않습니다.")
            return
        channel = self.bot.get_channel(channel_id)
        if not isinstance(channel, discord.TextChannel):
            log.warning("사용 방법 채널(%s)을 찾을 수 없습니다.", channel_id)
            return
        try:
            # 사용 방법 채널은 이 안내 전용이므로 봇이 올린 메시지는 모두 안내 메시지로 본다.
            await ensure_single_message(
                channel, self.bot.user, build_usage_embed(self.bot.config.lobby_channel_id), label="사용 방법 안내"
            )
        except discord.HTTPException:
            log.exception("사용 방법 안내를 확인하지 못했습니다.")
