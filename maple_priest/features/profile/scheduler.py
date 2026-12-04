"""일정에 따라 봇 프로필 사진을 자동으로 바꾸는 반복 작업."""

import logging

import discord
from discord.ext import commands, tasks

from . import schedule, state

log = logging.getLogger(__name__)


class AvatarScheduler(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    async def cog_load(self) -> None:
        self.update_avatar.start()

    async def cog_unload(self) -> None:
        self.update_avatar.cancel()

    @tasks.loop(minutes=1)
    async def update_avatar(self) -> None:
        number = schedule.current_avatar()
        if number == state.load_applied():
            return

        try:
            await self.bot.user.edit(avatar=schedule.read_avatar(number))
        except discord.HTTPException as e:
            # 기록을 바꾸지 않으므로 다음 확인(1분 뒤)에 다시 시도한다.
            log.warning("일정에 따른 프로필 사진(%d번) 변경 실패: %s", number, e)
            return

        state.save_applied(number)
        log.info("일정에 따라 프로필 사진을 %d번으로 변경", number)

    @update_avatar.before_loop
    async def _wait_until_ready(self) -> None:
        await self.bot.wait_until_ready()
