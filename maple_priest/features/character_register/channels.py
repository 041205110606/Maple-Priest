"""캐릭터 전용 카테고리와 채널 만들기."""

import discord

from .naming import INFO_CHANNEL_NAME, category_name


async def create_character_space(
    guild: discord.Guild, member: discord.Member, character_name: str
) -> tuple[discord.CategoryChannel, discord.TextChannel]:
    """등록한 사용자(와 봇)만 볼 수 있는 카테고리와 첫 채널(캐릭터 정보)을 만든다.

    서버 관리자는 Discord 규칙상 권한과 관계없이 모든 채널을 볼 수 있다.
    """
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        member: discord.PermissionOverwrite(
            view_channel=True, send_messages=True, read_message_history=True, attach_files=True, embed_links=True
        ),
        guild.me: discord.PermissionOverwrite(
            view_channel=True, send_messages=True, read_message_history=True, embed_links=True, manage_channels=True
        ),
    }
    reason = f"캐릭터 등록: {member} / {character_name}"

    category = await guild.create_category(category_name(member, character_name), overwrites=overwrites, reason=reason)
    try:
        info_channel = await guild.create_text_channel(
            INFO_CHANNEL_NAME, category=category, overwrites=overwrites, reason=reason
        )
    except discord.HTTPException:
        await category.delete(reason="캐릭터 등록 실패로 정리")
        raise
    return category, info_channel
