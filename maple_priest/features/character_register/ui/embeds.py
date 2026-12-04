"""캐릭터 정보 임베드 (확인 메시지, 정보 채널 첫 메시지에 함께 쓴다)."""

from typing import Any

import discord

from ....core.style import EMBED_COLOR
from ....media import CharacterImage
from ....nexon import CharacterBasic


def build_character_embed(basic: CharacterBasic, image: CharacterImage | None) -> discord.Embed:
    """image 가 있으면 크게 확대한 이미지를 아래쪽에, 없으면 원본 이미지를 작은 썸네일로 넣는다."""
    embed = discord.Embed(title=basic.character_name or "캐릭터", color=EMBED_COLOR)
    embed.add_field(name="월드", value=basic.world_name or "-")
    embed.add_field(name="직업", value=basic.character_class or "-")
    embed.add_field(name="레벨", value=f"Lv.{basic.character_level}" if basic.character_level is not None else "-")
    embed.add_field(name="길드", value=basic.character_guild_name or "없음")
    if image:
        embed.set_image(url=image.url)
    elif basic.character_image:
        embed.set_thumbnail(url=basic.character_image)
    return embed


def image_kwargs(image: CharacterImage | None) -> dict[str, Any]:
    """메시지 보내기에 넘길 첨부 파일 인자 (이미지가 없으면 빈 dict)."""
    return {"file": image.to_file()} if image else {}
