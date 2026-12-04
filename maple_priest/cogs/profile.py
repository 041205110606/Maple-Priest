"""봇 프로필 사진 기능.

- 시간대에 따라 프로필 사진을 자동으로 바꾼다 (일정은 maple_priest/avatar_schedule.py).
- 봇 소유자는 명령어로 직접 바꿀 수 있다. 직접 바꾼 사진은 다음 시간대가 시작될 때까지 유지된다.

봇의 프로필 사진은 모든 서버에 공통으로 적용되므로, 명령어는 봇 소유자(Discord 개발자 포털의
애플리케이션 소유자 또는 팀 멤버)만 사용할 수 있도록 제한한다.
"""

import logging
from datetime import datetime

import discord
from discord import app_commands
from discord.ext import commands, tasks

from .. import avatar_schedule as schedule

log = logging.getLogger(__name__)

ALLOWED_CONTENT_TYPES = {"image/png", "image/jpeg", "image/gif", "image/webp"}
MAX_AVATAR_BYTES = 8 * 1024 * 1024  # 8MB


async def is_bot_owner(interaction: discord.Interaction) -> bool:
    bot = interaction.client
    if isinstance(bot, commands.Bot) and await bot.is_owner(interaction.user):
        return True
    raise app_commands.CheckFailure("봇 소유자만 사용할 수 있는 명령어입니다.")


class Profile(commands.Cog):
    profile = app_commands.Group(name="프로필", description="봇 프로필 관리")

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.applied = schedule.load_applied()

    async def cog_load(self) -> None:
        self.scheduled_avatar.start()

    async def cog_unload(self) -> None:
        self.scheduled_avatar.cancel()

    # ── 자동 변경 ─────────────────────────────────────────────

    @tasks.loop(minutes=1)
    async def scheduled_avatar(self) -> None:
        number = schedule.avatar_for(datetime.now(schedule.KST))
        if number == self.applied:
            return

        try:
            await self.bot.user.edit(avatar=schedule.read_avatar(number))
        except discord.HTTPException as e:
            # 기록을 바꾸지 않으므로 다음 확인(1분 뒤)에 다시 시도한다.
            log.warning("일정에 따른 프로필 사진(%d번) 변경 실패: %s", number, e)
            return

        self._mark_applied(number)
        log.info("일정에 따라 프로필 사진을 %d번으로 변경", number)

    @scheduled_avatar.before_loop
    async def _wait_until_ready(self) -> None:
        await self.bot.wait_until_ready()

    def _mark_applied(self, number: int) -> None:
        self.applied = number
        schedule.save_applied(number)

    # ── 수동 변경 명령어 ─────────────────────────────────────

    @profile.command(name="사진변경", description="봇의 프로필 사진을 변경합니다. 다음 시간대가 시작될 때까지 유지됩니다.")
    @app_commands.describe(이미지="새 프로필 사진 (PNG, JPG, GIF, WEBP / 최대 8MB)")
    @app_commands.check(is_bot_owner)
    async def change_avatar(self, interaction: discord.Interaction, 이미지: discord.Attachment) -> None:
        content_type = (이미지.content_type or "").split(";")[0].strip().lower()
        if content_type not in ALLOWED_CONTENT_TYPES:
            await interaction.response.send_message(
                "이미지 파일(PNG, JPG, GIF, WEBP)만 사용할 수 있습니다.", ephemeral=True
            )
            return
        if 이미지.size > MAX_AVATAR_BYTES:
            await interaction.response.send_message("이미지 크기는 8MB 이하여야 합니다.", ephemeral=True)
            return

        await interaction.response.defer(ephemeral=True, thinking=True)
        data = await 이미지.read()
        if await self._edit_avatar(interaction, data, "프로필 사진을 변경했습니다. 다음 시간대가 시작되면 일정에 따른 사진으로 돌아갑니다."):
            # 지금 시간대는 처리한 것으로 기록해, 다음 시간대까지 자동 변경이 덮어쓰지 않게 한다.
            self._mark_applied(schedule.avatar_for(datetime.now(schedule.KST)))

    @profile.command(name="사진초기화", description="봇의 프로필 사진을 지금 시간대의 일정 사진으로 되돌립니다.")
    @app_commands.check(is_bot_owner)
    async def reset_avatar(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(ephemeral=True, thinking=True)
        number = schedule.avatar_for(datetime.now(schedule.KST))
        if await self._edit_avatar(interaction, schedule.read_avatar(number), f"프로필 사진을 지금 시간대의 일정 사진({number}번)으로 되돌렸습니다."):
            self._mark_applied(number)

    async def _edit_avatar(self, interaction: discord.Interaction, data: bytes, done_message: str) -> bool:
        try:
            await self.bot.user.edit(avatar=data)
        except discord.HTTPException as e:
            if e.status == 429:
                message = "프로필 사진 변경 횟수 제한에 걸렸습니다. 잠시 후 다시 시도하세요."
            else:
                message = f"프로필 사진을 변경하지 못했습니다: {e.text or e}"
            await interaction.followup.send(message, ephemeral=True)
            return False

        embed = discord.Embed(description=done_message, color=discord.Color.green())
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        await interaction.followup.send(embed=embed, ephemeral=True)
        return True

    async def cog_app_command_error(
        self, interaction: discord.Interaction, error: app_commands.AppCommandError
    ) -> None:
        if isinstance(error, app_commands.CheckFailure):
            message = str(error) or "이 명령어를 사용할 권한이 없습니다."
        else:
            message = "명령어 처리 중 오류가 발생했습니다."
        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)
        if not isinstance(error, app_commands.CheckFailure):
            raise error


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Profile(bot))
