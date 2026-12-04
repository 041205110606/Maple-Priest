"""로비 안내 임베드와 "캐릭터 등록" 버튼.

버튼은 관리자가 아니어도 누구나 누를 수 있다 (관리자 검사는 슬래시 명령어에만 적용된다).
"""

import discord

from ....core.style import EMBED_COLOR
from .form import RegisterModal

REGISTER_BUTTON_ID = "maple_priest:character_register"
API_KEY_GUIDE_URL = "https://openapi.nexon.com"


def build_guide_embed() -> discord.Embed:
    embed = discord.Embed(
        title="캐릭터 등록",
        description=(
            "아래 **캐릭터 등록** 버튼을 눌러 캐릭터명과 Nexon Open API Key를 입력하세요.\n"
            "등록이 끝나면 본인만 볼 수 있는 캐릭터 전용 카테고리와 채널이 만들어집니다."
        ),
        color=EMBED_COLOR,
    )
    embed.add_field(
        name="Open API Key 발급",
        value=f"[Nexon Open API]({API_KEY_GUIDE_URL})에 로그인한 뒤 애플리케이션을 등록하면 발급받을 수 있습니다.",
        inline=False,
    )
    embed.add_field(
        name="안내",
        value="입력한 API Key는 캐릭터 정보 조회에만 사용됩니다.",
        inline=False,
    )
    return embed


class RegisterView(discord.ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @discord.ui.button(label="캐릭터 등록", style=discord.ButtonStyle.primary, emoji="📝", custom_id=REGISTER_BUTTON_ID)
    async def register(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        if interaction.guild is None:
            await interaction.response.send_message("서버에서만 사용할 수 있습니다.", ephemeral=True)
            return
        await interaction.response.send_modal(RegisterModal())
