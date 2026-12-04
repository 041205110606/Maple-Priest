"""캐릭터 등록 처리 (중복 확인 → 전용 공간 만들기 → 저장)."""

import asyncio
import logging
import sqlite3
from collections import defaultdict

import discord

from ...media import CharacterImage
from ...nexon import CharacterBasic
from ...storage import Character
from .channels import create_character_space
from .ui.embeds import build_character_embed, image_kwargs

log = logging.getLogger(__name__)

# 같은 캐릭터를 동시에 등록해 공간이 두 번 만들어지는 것을 막는다. 키: (서버 ID, ocid)
_locks: defaultdict[tuple[int, str], asyncio.Lock] = defaultdict(asyncio.Lock)


class RegistrationError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


def duplicate_message(guild: discord.Guild, user_id: int, existing: Character) -> str:
    if existing.user_id == user_id:
        channel = guild.get_channel(existing.info_channel_id)
        where = f" {channel.mention}" if channel else ""
        return f"**{existing.character_name}** 캐릭터는 이미 등록한 캐릭터입니다.{where}"
    return f"**{existing.character_name}** 캐릭터는 이미 다른 사용자가 등록한 캐릭터입니다."


async def register_character(
    bot,
    guild: discord.Guild,
    member: discord.Member,
    ocid: str,
    api_key: str,
    basic: CharacterBasic,
    image: CharacterImage | None = None,
) -> discord.TextChannel:
    """등록을 마치고 캐릭터 정보 채널을 돌려준다. 실패하면 RegistrationError."""
    name = basic.character_name  # Nexon에 등록된 정확한 캐릭터명

    async with _locks[(guild.id, ocid)]:
        # 확인 메시지를 보는 동안 누군가 먼저 등록했을 수 있으므로 다시 확인한다.
        existing = bot.characters.find_by_ocid(guild.id, ocid)
        if existing:
            raise RegistrationError(duplicate_message(guild, member.id, existing))

        try:
            category, info_channel = await create_character_space(guild, member, name)
        except discord.HTTPException as e:
            log.exception("캐릭터 채널 생성 실패 (%s / %s)", member, name)
            raise RegistrationError(f"채널을 만들지 못했습니다. 관리자에게 문의하세요. ({e.status})") from e

        try:
            bot.characters.add(
                guild_id=guild.id,
                user_id=member.id,
                character_name=name,
                ocid=ocid,
                api_key=api_key,
                category_id=category.id,
                info_channel_id=info_channel.id,
            )
        except sqlite3.Error as e:
            log.exception("캐릭터 저장 실패 (%s / %s)", member, name)
            await info_channel.delete(reason="캐릭터 등록 실패로 정리")
            await category.delete(reason="캐릭터 등록 실패로 정리")
            raise RegistrationError("캐릭터를 저장하지 못했습니다. 관리자에게 문의하세요.") from e

    log.info("캐릭터 등록: %s / %s (ocid=%s)", member, name, ocid)

    welcome = build_character_embed(basic, image)
    welcome.description = f"{member.mention} 님의 **{name}** 캐릭터 채널입니다.\n이 카테고리는 본인과 관리자만 볼 수 있습니다."
    await info_channel.send(embed=welcome, **image_kwargs(image))
    return info_channel
