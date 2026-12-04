"""명령어 권한 검사."""

import discord


def is_admin(interaction: discord.Interaction) -> bool:
    """서버 안에서 관리자 권한을 가진 사람인지 확인한다."""
    if interaction.guild is None or not isinstance(interaction.user, discord.Member):
        return False
    return interaction.user.guild_permissions.administrator
