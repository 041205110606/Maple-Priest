"""사용 방법 안내 기능.

사용 방법 채널(USAGE_CHANNEL_ID)에 안내 메시지를 하나만 계속 유지한다.
자동 업데이트 작업(jobs.py)으로 등록되어, 내용(content.py)이 바뀌었으면 다시 올리지 않고 임베드만 수정한다.
기능이 추가되거나 바뀌면 content.py 를 고친다.
"""

from discord.ext.commands import Bot

from ...core.maintenance import KIND_FEATURE
from .jobs import usage_guide_job


async def setup(bot: Bot) -> None:
    bot.maintenance.register("사용 방법 안내", KIND_FEATURE, usage_guide_job)
