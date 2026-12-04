"""안내 메시지, "캐릭터 등록" 버튼, 입력 창(모달).

버튼은 관리자가 아니어도 누구나 누를 수 있다 (관리자 검사는 슬래시 명령어에만 적용된다).
"""

import asyncio
import logging
import sqlite3
from collections import defaultdict

import discord

from ...nexon import NexonAPIError
from .channels import create_character_space

log = logging.getLogger(__name__)

REGISTER_BUTTON_ID = "maple_priest:character_register"
API_KEY_GUIDE_URL = "https://openapi.nexon.com"

# 같은 사용자가 등록을 동시에 여러 번 제출해 카테고리가 중복으로 생기는 것을 막는다.
_user_locks: defaultdict[int, asyncio.Lock] = defaultdict(asyncio.Lock)


def build_guide_embed() -> discord.Embed:
    embed = discord.Embed(
        title="캐릭터 등록",
        description=(
            "아래 **캐릭터 등록** 버튼을 눌러 캐릭터명과 Nexon Open API Key를 입력하세요.\n"
            "등록이 끝나면 본인만 볼 수 있는 캐릭터 전용 카테고리와 채널이 만들어집니다."
        ),
        color=discord.Color.blurple(),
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

        async with _user_locks[member.id]:
            # 1) Key와 캐릭터명 확인
            try:
                ocid = await bot.nexon.get_ocid(api_key, character_name)
            except NexonAPIError as e:
                log.info("캐릭터 등록 실패 (%s / %s): %s", member, character_name, e)
                await interaction.followup.send(e.user_message, ephemeral=True)
                return

            # 2) 이미 등록한 캐릭터인지 확인
            existing = bot.characters.find(guild.id, member.id, ocid)
            if existing:
                channel = guild.get_channel(existing.info_channel_id)
                where = f" {channel.mention}" if channel else ""
                await interaction.followup.send(f"**{character_name}** 캐릭터는 이미 등록되어 있습니다.{where}", ephemeral=True)
                return

            # 3) 전용 카테고리와 채널 만들기
            try:
                category, info_channel = await create_character_space(guild, member, character_name)
            except discord.HTTPException as e:
                log.exception("캐릭터 채널 생성 실패 (%s / %s)", member, character_name)
                await interaction.followup.send(f"채널을 만들지 못했습니다. 관리자에게 문의하세요. ({e.status})", ephemeral=True)
                return

            # 4) 저장
            try:
                bot.characters.add(
                    guild_id=guild.id,
                    user_id=member.id,
                    character_name=character_name,
                    ocid=ocid,
                    api_key=api_key,
                    category_id=category.id,
                    info_channel_id=info_channel.id,
                )
            except sqlite3.Error:
                log.exception("캐릭터 저장 실패 (%s / %s)", member, character_name)
                await info_channel.delete(reason="캐릭터 등록 실패로 정리")
                await category.delete(reason="캐릭터 등록 실패로 정리")
                await interaction.followup.send("캐릭터를 저장하지 못했습니다. 관리자에게 문의하세요.", ephemeral=True)
                return

        log.info("캐릭터 등록: %s / %s (ocid=%s)", member, character_name, ocid)
        await info_channel.send(
            embed=discord.Embed(
                title=f"{character_name} 정보",
                description=f"{member.mention} 님의 **{character_name}** 캐릭터 채널입니다.\n이 카테고리는 본인과 관리자만 볼 수 있습니다.",
                color=discord.Color.green(),
            )
        )
        await interaction.followup.send(f"**{character_name}** 캐릭터를 등록했습니다. {info_channel.mention}", ephemeral=True)

    async def on_error(self, interaction: discord.Interaction, error: Exception) -> None:
        log.exception("캐릭터 등록 처리 중 오류", exc_info=error)
        message = "캐릭터 등록 중 오류가 발생했습니다. 잠시 후 다시 시도하세요."
        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)
