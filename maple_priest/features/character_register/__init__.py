"""캐릭터 등록 기능.

로비 채널(LOBBY_CHANNEL_ID)의 안내 메시지는 하나만 계속 유지하며, 내용이 바뀌었으면 임베드만 수정하고
없을 때만 새로 올린다. 사용자는 메시지 하단의 "캐릭터 등록" 버튼을 눌러 캐릭터명과 Nexon Open API Key를 입력한다.
봇이 캐릭터를 찾아 정보를 보여 주고, 사용자가 "맞아요"를 누르면 그 사용자만 볼 수 있는
카테고리(서버 이름-캐릭터명)와 첫 채널(캐릭터 정보)을 만든다.
이름 규칙은 naming.py 에 있다.
로비 안내 확인과 이름 규칙 소급 적용은 자동 업데이트 작업(jobs.py)으로 등록되어
봇이 켜질 때, 1시간마다, 관리자 채널의 업데이트 버튼을 누를 때 실행된다.
"""

from discord.ext.commands import Bot

from ...core.maintenance import KIND_CHANNELS, KIND_FEATURE
from .jobs import channel_names_job, lobby_guide_job
from .ui.guide import RegisterView


async def setup(bot: Bot) -> None:
    # 버튼이 봇 재시작 후에도 동작하도록 고정 custom_id 로 등록한다.
    bot.add_view(RegisterView())
    bot.maintenance.register("로비 안내", KIND_FEATURE, lobby_guide_job)
    bot.maintenance.register("채널/카테고리 이름", KIND_CHANNELS, channel_names_job)
