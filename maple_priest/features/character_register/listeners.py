"""봇이 켜질 때 로비 안내 메시지를 확인하는 리스너."""

import logging

import discord
from discord.ext import commands

from .lobby import ensure_guide_message

log = logging.getLogger(__name__)


class LobbyGuide(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._checked = False

    @commands.Cog.listener()
    async def on_ready(self) -> None:
        # on_ready 는 재연결 때마다 다시 불리므로 처음 한 번만 확인한다.
        if self._checked:
            return
        self._checked = True

        channel_id = self.bot.config.lobby_channel_id
        if not channel_id:
            log.warning("LOBBY_CHANNEL_ID 가 설정되지 않아 로비 안내 메시지를 올리지 않습니다.")
            return
        channel = self.bot.get_channel(channel_id)
        if not isinstance(channel, discord.TextChannel):
            log.warning("로비 채널(%s)을 찾을 수 없습니다.", channel_id)
            return
        try:
            await ensure_guide_message(channel, self.bot.user)
        except discord.HTTPException:
            log.exception("로비 안내 메시지를 확인하지 못했습니다.")
