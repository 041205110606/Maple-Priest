"""모든 슬래시 명령어에 공통으로 적용되는 명령어 트리.

관리자 외에는 어떤 명령어도 실행할 수 없도록 여기서 한 번에 막는다.
(각 명령어 그룹에는 default_permissions 도 지정해, 관리자가 아니면 목록에도 보이지 않게 한다.)
"""

import discord
from discord import app_commands

from .checks import is_admin

ADMIN_ONLY_MESSAGE = "관리자만 사용할 수 있는 명령어입니다."


class AdminOnlyTree(app_commands.CommandTree):
    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if is_admin(interaction):
            return True
        await interaction.response.send_message(ADMIN_ONLY_MESSAGE, ephemeral=True)
        return False
