"""봇 프로필 사진 변경 기능.

봇의 프로필 사진은 모든 서버에 공통으로 적용되므로, 봇 소유자(Discord 개발자 포털의
애플리케이션 소유자 또는 팀 멤버)만 사용할 수 있도록 제한한다.
"""

import discord
from discord import app_commands
from discord.ext import commands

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

    @profile.command(name="사진변경", description="봇의 프로필 사진을 변경합니다.")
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
        await self._edit_avatar(interaction, data, "프로필 사진을 변경했습니다.")

    @profile.command(name="사진초기화", description="봇의 프로필 사진을 기본 이미지로 되돌립니다.")
    @app_commands.check(is_bot_owner)
    async def reset_avatar(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(ephemeral=True, thinking=True)
        await self._edit_avatar(interaction, None, "프로필 사진을 기본 이미지로 되돌렸습니다.")

    async def _edit_avatar(self, interaction: discord.Interaction, data: bytes | None, done_message: str) -> None:
        try:
            await self.bot.user.edit(avatar=data)
        except discord.HTTPException as e:
            if e.status == 429:
                message = "프로필 사진 변경 횟수 제한에 걸렸습니다. 잠시 후 다시 시도하세요."
            else:
                message = f"프로필 사진을 변경하지 못했습니다: {e.text or e}"
            await interaction.followup.send(message, ephemeral=True)
            return

        embed = discord.Embed(description=done_message, color=discord.Color.green())
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        await interaction.followup.send(embed=embed, ephemeral=True)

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
