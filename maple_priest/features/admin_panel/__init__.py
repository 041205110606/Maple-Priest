"""관리자 채널 기능 (ADMIN_CHANNEL_ID).

- 봇이 한 일(신규 업데이트, 기능 소급 적용, 채널/카테고리 소급 적용, 수동 업데이트)을 기록으로 남긴다.
  이 채널은 메시지를 하나만 유지하는 규칙이 없어, 기록은 계속 쌓인다.
- 현재 버전, 마지막 확인/업데이트 시간을 보여 주는 상태 메시지를 항상 채널 맨 아래에 둔다.
  상태 메시지의 "업데이트" 버튼으로 자동 업데이트 작업(core/maintenance.py)을 지금 바로 실행할 수 있다.
"""

from discord.ext.commands import Bot

from .listeners import AdminPanel
from .ui.update_view import UpdateView


async def setup(bot: Bot) -> None:
    bot.add_view(UpdateView())
    cog = AdminPanel(bot)
    await bot.add_cog(cog)
    bot.maintenance.add_listener(cog.on_maintenance_report)
