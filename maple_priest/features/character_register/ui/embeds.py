"""캐릭터 정보 임베드 (확인 메시지, 정보 채널 첫 메시지에 함께 쓴다)."""

import discord

from ....core.style import EMBED_COLOR
from ....nexon import CharacterBasic


def build_character_embed(basic: CharacterBasic) -> discord.Embed:
    embed = discord.Embed(title=basic.character_name or "캐릭터", color=EMBED_COLOR)
    embed.add_field(name="월드", value=basic.world_name or "-")
    embed.add_field(name="직업", value=basic.character_class or "-")
    embed.add_field(name="레벨", value=f"Lv.{basic.character_level}" if basic.character_level is not None else "-")
    embed.add_field(name="길드", value=basic.character_guild_name or "없음")
    if basic.character_image:
        embed.set_thumbnail(url=basic.character_image)
    return embed
