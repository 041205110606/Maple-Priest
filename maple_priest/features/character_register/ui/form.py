"""캐릭터명과 API Key 입력 창.

제출하면 캐릭터를 찾아 본인에게만 보이는 확인 메시지를 띄운다 (등록은 확인 후에 한다).
"""

import logging

import discord

from ....media import fetch_character_image
from ....nexon import NexonAPIError
from ..registration import duplicate_message
from .confirm import ConfirmView
from .embeds import build_character_embed, image_kwargs

log = logging.getLogger(__name__)


class RegisterModal(discord.ui.Modal, title="캐릭터 등록"):
    character_name = discord.ui.TextInput(label="캐릭터명", placeholder="메이플스토리 캐릭터명", min_length=1, max_length=12)
    api_key = discord.ui.TextInput(label="Open API Key", placeholder="Nexon Open API에서 발급받은 Key", max_length=200)

    async def on_submit(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(ephemeral=True, thinking=True)

        bot = interaction.client
        guild = interaction.guild
        member = interaction.user
        if guild is None or not isinstance(member, discord.Member):
            await interaction.followup.send("서버에서만 사용할 수 있습니다.", ephemeral=True)
            return

        character_name = self.character_name.value.strip()
        api_key = self.api_key.value.strip()

        # 1) 캐릭터 찾기 (Key 확인 겸) — 없는 캐릭터면 여기서 안내
        try:
            ocid = await bot.nexon.get_ocid(api_key, character_name)
        except NexonAPIError as e:
            log.info("캐릭터 조회 실패 (%s / %s): %s", member, character_name, e)
            await interaction.followup.send(e.user_message, ephemeral=True)
            return

        # 2) 이미 등록된 캐릭터인지
        existing = bot.characters.find_by_ocid(guild.id, ocid)
        if existing:
            await interaction.followup.send(duplicate_message(guild, member.id, existing), ephemeral=True)
            return

        # 3) 캐릭터 정보를 보여 주고 맞는지 확인
        try:
            basic = await bot.nexon.get_character_basic(api_key, ocid)
        except NexonAPIError as e:
            log.info("캐릭터 기본 정보 조회 실패 (%s / %s): %s", member, character_name, e)
            await interaction.followup.send(e.user_message, ephemeral=True)
            return
        if not basic.character_name:
            basic.character_name = character_name  # 응답에 이름이 비어 있으면 입력한 이름을 쓴다

        image = await fetch_character_image(bot.http_session, basic.character_image)  # 크게 확대한 이미지
        view = ConfirmView(ocid=ocid, api_key=api_key, basic=basic, image=image)
        view.message = await interaction.followup.send(
            content="이 캐릭터가 맞나요?",
            embed=build_character_embed(basic, image),
            view=view,
            ephemeral=True,
            wait=True,
            **image_kwargs(image),
        )

    async def on_error(self, interaction: discord.Interaction, error: Exception) -> None:
        log.exception("캐릭터 등록 입력 처리 중 오류", exc_info=error)
        message = "캐릭터 등록 중 오류가 발생했습니다. 잠시 후 다시 시도하세요."
        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)
