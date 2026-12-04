"""여러 기능에서 함께 쓰는 명령어 권한 검사."""

import discord
from discord import app_commands
from discord.ext import commands


async def is_bot_owner(interaction: discord.Interaction) -> bool:
    """봇 소유자(Discord 개발자 포털의 애플리케이션 소유자 또는 팀 멤버)만 통과."""
    bot = interaction.client
    if isinstance(bot, commands.Bot) and await bot.is_owner(interaction.user):
        return True
    raise app_commands.CheckFailure("봇 소유자만 사용할 수 있는 명령어입니다.")
