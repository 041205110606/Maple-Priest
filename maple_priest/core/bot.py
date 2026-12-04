import logging

import discord
from discord.ext import commands

from .config import Config

log = logging.getLogger(__name__)

# 기능은 maple_priest/features/ 아래에 기능별 폴더로 둔다.
EXTENSIONS = (
    "maple_priest.features.profile",
)


class MaplePriestBot(commands.Bot):
    def __init__(self, config: Config) -> None:
        super().__init__(command_prefix=commands.when_mentioned, intents=discord.Intents.default())
        self.config = config

    async def setup_hook(self) -> None:
        for ext in EXTENSIONS:
            await self.load_extension(ext)

        if self.config.dev_guild_id:
            guild = discord.Object(id=self.config.dev_guild_id)
            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
            log.info("개발 서버(%s)에 슬래시 명령어 %d개 동기화", self.config.dev_guild_id, len(synced))
        else:
            synced = await self.tree.sync()
            log.info("전역 슬래시 명령어 %d개 동기화", len(synced))

    async def on_ready(self) -> None:
        log.info("로그인: %s (ID: %s)", self.user, self.user.id if self.user else "?")
