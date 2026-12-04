"""봇 프로필 사진 기능 (시간대별 자동 변경 + 수동 변경 명령어)."""

from discord.ext.commands import Bot

from .commands import ProfileCommands
from .scheduler import AvatarScheduler


async def setup(bot: Bot) -> None:
    await bot.add_cog(AvatarScheduler(bot))
    await bot.add_cog(ProfileCommands(bot))
