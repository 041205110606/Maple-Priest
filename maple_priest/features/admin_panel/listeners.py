"""자동 업데이트 결과를 받아 관리자 채널에 기록을 남기고, 상태 메시지를 맨 아래로 유지한다."""

import asyncio
import logging

import discord
from discord.ext import commands

from ...core.maintenance import KIND_MANUAL, KIND_RELEASE, TRIGGER_MANUAL, MaintenanceReport
from ...version import VERSION, releases_since
from .board import build_board_embed, keep_board_latest
from .history import build_change_embeds, build_error_embed, build_manual_embed, build_release_embed
from .state import PanelState
from .ui.update_view import UpdateView

log = logging.getLogger(__name__)

REFRESH_DELAY = 2  # 다른 메시지가 올라온 뒤 상태 메시지를 다시 내릴 때까지 기다리는 시간(초)


class AdminPanel(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.state = PanelState.load()
        self._board_lock = asyncio.Lock()
        self._tasks: set[asyncio.Task] = set()

    def _channel(self) -> discord.TextChannel | None:
        channel_id = self.bot.config.admin_channel_id
        if not channel_id:
            return None
        channel = self.bot.get_channel(channel_id)
        return channel if isinstance(channel, discord.TextChannel) else None

    # --- 자동 업데이트 결과 처리 (core/maintenance.py 가 부른다) ---

    async def on_maintenance_report(self, report: MaintenanceReport) -> None:
        state = self.state
        channel = self._channel()
        if channel is None:
            log.warning("ADMIN_CHANNEL_ID 가 없거나 관리자 채널을 찾을 수 없어 기록을 남기지 않습니다.")

        posts: list[tuple[str, discord.Embed]] = []  # (분류, 임베드)
        releases = releases_since(state.announced_version) if state.announced_version != VERSION else []
        posts += [(KIND_RELEASE, build_release_embed(r, report.finished_at)) for r in releases]
        if report.trigger == TRIGGER_MANUAL:
            posts.append((KIND_MANUAL, build_manual_embed(report)))
        else:
            posts += build_change_embeds(report)

        errors = [f"{r.job.name if r.job else '?'}: {r.error}" for r in report.errors]
        # 자동 확인 오류는 지난번과 다를 때만 기록한다 (같은 오류가 1시간마다 쌓이지 않게)
        post_error = report.trigger != TRIGGER_MANUAL and errors and errors != state.last_check_errors

        state.last_checked_at = report.finished_at
        state.last_check_trigger = report.trigger
        state.last_check_actor_id = report.actor_id
        state.last_check_errors = errors
        if posts:
            state.last_updated_at = report.finished_at
            state.last_update_kinds = list(dict.fromkeys(kind for kind, _ in posts))

        if channel is not None:
            try:
                for _, embed in posts:
                    await channel.send(embed=embed)
                if post_error:
                    await channel.send(embed=build_error_embed(report))
                if releases:
                    state.announced_version = VERSION
            except discord.HTTPException:
                log.exception("관리자 채널에 기록을 남기지 못했습니다.")
        state.save()
        await self.refresh_board()

    # --- 상태 메시지 ---

    async def refresh_board(self) -> None:
        channel = self._channel()
        if channel is None:
            return
        async with self._board_lock:
            embed = build_board_embed(
                self.state,
                job_names=[job.name for job in self.bot.maintenance.jobs],
                next_auto_run=self.bot.maintenance.next_auto_run,
            )
            try:
                board = await keep_board_latest(
                    channel, self.bot.user, embed, UpdateView(), known_id=self.state.board_message_id
                )
            except discord.HTTPException:
                log.exception("관리자 채널 상태 메시지를 올리지 못했습니다.")
                return
            if board.id != self.state.board_message_id:
                self.state.board_message_id = board.id
                self.state.save()

    def _refresh_soon(self) -> None:
        async def later() -> None:
            await asyncio.sleep(REFRESH_DELAY)
            await self.refresh_board()

        task = asyncio.create_task(later())
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message) -> None:
        # 관리자 채널에 다른 메시지(사람, 명령어 응답 등)가 올라오면 상태 메시지를 다시 맨 아래로 내린다.
        if message.channel.id != self.bot.config.admin_channel_id or message.id == self.state.board_message_id:
            return
        self._refresh_soon()

    @commands.Cog.listener()
    async def on_raw_message_delete(self, payload: discord.RawMessageDeleteEvent) -> None:
        # 누군가 상태 메시지를 지우면 다시 올린다.
        if payload.message_id == self.state.board_message_id:
            self._refresh_soon()
