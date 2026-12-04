"""자동 업데이트 작업: 사용 방법 채널의 안내 메시지를 content.py 내용으로 유지한다."""

from ...core.channels import get_text_channel
from ...core.maintenance import JobResult
from ...core.single_message import ensure_single_message
from .content import build_usage_embed

LABEL = "사용 방법 안내"


async def usage_guide_job(bot) -> JobResult:
    channel_id = bot.config.usage_channel_id
    if not channel_id:
        return JobResult(summary="USAGE_CHANNEL_ID 가 설정되지 않아 건너뜀")
    channel = get_text_channel(bot, channel_id, "사용방법")
    # 사용 방법 채널은 이 안내 전용이므로 봇이 올린 메시지는 모두 안내 메시지로 본다.
    result = await ensure_single_message(
        channel, bot.user, build_usage_embed(bot.config.lobby_channel_id), label=LABEL
    )
    return JobResult(changes=result.describe(LABEL), summary="변경 있음" if result.changed else "최신 상태")
