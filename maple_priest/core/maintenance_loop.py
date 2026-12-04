"""봇이 켜질 때 한 번, 그 뒤 1시간마다 자동 업데이트 작업(maintenance.py)을 실행하는 반복 작업."""

import logging

from discord.ext import commands, tasks

from .maintenance import INTERVAL, TRIGGER_HOURLY, TRIGGER_STARTUP, utcnow

log = logging.getLogger(__name__)


class MaintenanceLoop(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._first = True

    async def cog_load(self) -> None:
        self.run_jobs.start()

    async def cog_unload(self) -> None:
        self.run_jobs.cancel()

    @tasks.loop(seconds=INTERVAL.total_seconds())
    async def run_jobs(self) -> None:
        trigger = TRIGGER_STARTUP if self._first else TRIGGER_HOURLY
        self._first = False
        self.bot.maintenance.next_auto_run = utcnow() + INTERVAL
        try:
            await self.bot.maintenance.run(trigger)
        except Exception:
            # 반복 작업이 멈추지 않도록 여기서 막는다.
            log.exception("자동 업데이트 실행 중 오류")

    @run_jobs.before_loop
    async def _wait_until_ready(self) -> None:
        # 첫 실행은 봇이 준비되자마자 (= 봇이 켜질 때), 그 뒤로 1시간마다
        await self.bot.wait_until_ready()
