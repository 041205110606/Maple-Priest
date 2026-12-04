import logging

import aiohttp
import discord
from discord.ext import commands

from .. import storage
from ..nexon import NexonClient
from .config import Config
from .maintenance import Maintenance
from .maintenance_loop import MaintenanceLoop
from .tree import AdminOnlyTree

log = logging.getLogger(__name__)

# 기능은 maple_priest/features/ 아래에 기능별 폴더로 둔다.
EXTENSIONS = (
    "maple_priest.features.profile",
    "maple_priest.features.character_register",
    "maple_priest.features.usage_guide",
    "maple_priest.features.admin_panel",
)


class MaplePriestBot(commands.Bot):
    # setup_hook 에서 준비되는 공용 자원 (기능들이 interaction.client 로 꺼내 쓴다)
    http_session: aiohttp.ClientSession
    nexon: NexonClient
    characters: storage.CharacterRepository
    maintenance: Maintenance

    def __init__(self, config: Config) -> None:
        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=discord.Intents.default(),
            tree_cls=AdminOnlyTree,
        )
        self.config = config
        self.db = storage.connect()
        self.characters = storage.CharacterRepository(self.db)
        # 자동 업데이트 작업 묶음. 기능들이 setup 에서 작업을 등록한다.
        self.maintenance = Maintenance(self)

    async def setup_hook(self) -> None:
        self.http_session = aiohttp.ClientSession(trust_env=True)
        self.nexon = NexonClient(self.http_session)

        for ext in EXTENSIONS:
            await self.load_extension(ext)
        # 봇이 켜질 때 + 1시간마다 등록된 자동 업데이트 작업 실행
        await self.add_cog(MaintenanceLoop(self))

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

    async def close(self) -> None:
        await super().close()
        if hasattr(self, "http_session"):
            await self.http_session.close()
        self.db.close()

    async def on_ready(self) -> None:
        log.info("로그인: %s (ID: %s)", self.user, self.user.id if self.user else "?")
        c = self.config
        log.info(
            "채널 설정 - 로비: %s, 사용방법: %s, 관리자: %s",
            c.lobby_channel_id or "없음", c.usage_channel_id or "없음", c.admin_channel_id or "없음",
        )
