"""설정된 채널 ID 로 텍스트 채널 찾기."""

import discord


class ChannelNotFound(RuntimeError):
    pass


def get_text_channel(bot: discord.Client, channel_id: int, label: str) -> discord.TextChannel:
    """채널이 없거나 텍스트 채널이 아니면 ChannelNotFound (자동 업데이트 기록에 오류로 남는다)."""
    channel = bot.get_channel(channel_id)
    if not isinstance(channel, discord.TextChannel):
        raise ChannelNotFound(f"{label} 채널({channel_id})을 찾을 수 없습니다.")
    return channel
