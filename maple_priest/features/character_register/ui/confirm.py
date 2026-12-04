"""찾은 캐릭터가 맞는지 확인하는 메시지 (본인에게만 보임)."""

import logging

import discord

from ....media import CharacterImage
from ....nexon import CharacterBasic
from ..registration import RegistrationError, register_character

log = logging.getLogger(__name__)

CONFIRM_TIMEOUT_SECONDS = 180
RETRY_HINT = "다시 등록하려면 로비의 **캐릭터 등록** 버튼을 눌러 주세요."


class ConfirmView(discord.ui.View):
    message: discord.WebhookMessage | None = None

    def __init__(self, *, ocid: str, api_key: str, basic: CharacterBasic, image: CharacterImage | None) -> None:
        super().__init__(timeout=CONFIRM_TIMEOUT_SECONDS)
        self.ocid = ocid
        self.api_key = api_key
        self.basic = basic
        self.image = image  # 확인 메시지에 쓴 확대 이미지 (정보 채널에도 다시 쓴다)

    @discord.ui.button(label="맞아요", style=discord.ButtonStyle.success, emoji="✅")
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        self.stop()
        await interaction.response.edit_message(content="⏳ 등록 중입니다...", view=None)
        try:
            info_channel = await register_character(
                interaction.client, interaction.guild, interaction.user, self.ocid, self.api_key, self.basic, self.image
            )
        except RegistrationError as e:
            await interaction.edit_original_response(content=e.message)
            return
        await interaction.edit_original_response(
            content=f"✅ **{self.basic.character_name}** 캐릭터를 등록했습니다. {info_channel.mention}"
        )

    @discord.ui.button(label="아니에요", style=discord.ButtonStyle.secondary, emoji="✖️")
    async def cancel(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        self.stop()
        await interaction.response.edit_message(
            content=f"등록을 취소했습니다. 캐릭터명을 확인한 뒤 {RETRY_HINT}", embed=None, attachments=[], view=None
        )

    async def on_timeout(self) -> None:
        if self.message is None:
            return
        try:
            await self.message.edit(
                content=f"확인 시간({CONFIRM_TIMEOUT_SECONDS // 60}분)이 지나 등록이 취소되었습니다. {RETRY_HINT}",
                embed=None,
                attachments=[],
                view=None,
            )
        except discord.HTTPException:
            pass

    async def on_error(self, interaction: discord.Interaction, error: Exception, item: discord.ui.Item) -> None:
        log.exception("캐릭터 등록 확인 처리 중 오류", exc_info=error)
        message = "캐릭터 등록 중 오류가 발생했습니다. 잠시 후 다시 시도하세요."
        if interaction.response.is_done():
            await interaction.edit_original_response(content=message, embed=None, attachments=[], view=None)
        else:
            await interaction.response.edit_message(content=message, embed=None, attachments=[], view=None)
