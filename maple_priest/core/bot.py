import logging

import discord
from discord.ext import commands

from .config import Config
from .tree import AdminOnlyTree

log = logging.getLogger(__name__)

# 기능은 maple_priest/features/ 아래에 기능별 폴더로 둔다.
EXTENSIONS = (
    "maple_priest.features.profile",
)


class MaplePriestBot(commands.Bot):
    def __init__(self, config: Config) -> None:
        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=discord.Intents.default(),
            tree_cls=AdminOnlyTree,
        )
        self.config = config

    async def setup_hook(self) -> None:
        for ext in EXTENSIONS:
            await self.load_extension(ext)

        if self.config.guild_id:
            # 전용 서버에만 명령어를 등록하고, 전역 명령어는 비워서 같은 명령어가 두 번 보이지 않게 한다.
            guild = discord.Object(id=self.config.guild_id)
            self.tree.copy_global_to(guild=guild)
            self.tree.clear_commands(guild=None)
            synced = await self.tree.sync(guild=guild)
            await self.tree.sync()
            log.info("전용 서버(%s)에 슬래시 명령어 %d개 동기화", self.config.guild_id, len(synced))
        else:
            synced = await self.tree.sync()
            log.info("전역 슬래시 명령어 %d개 동기화", len(synced))

    async def on_ready(self) -> None:
        log.info("로그인: %s (ID: %s)", self.user, self.user.id if self.user else "?")
