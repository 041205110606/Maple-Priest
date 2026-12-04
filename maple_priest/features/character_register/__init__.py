"""캐릭터 등록 기능.

봇이 켜지면 로비 채널(LOBBY_CHANNEL_ID)의 안내 메시지를 확인한다. 안내 메시지는 하나만 계속 유지하며,
내용이 바뀌었으면 임베드만 수정하고 없을 때만 새로 올린다.
사용자는 메시지 하단의 "캐릭터 등록" 버튼을 눌러 캐릭터명과 Nexon Open API Key를 입력한다.
봇이 캐릭터를 찾아 정보를 보여 주고, 사용자가 "맞아요"를 누르면 그 사용자만 볼 수 있는
카테고리(서버 이름-캐릭터명)와 첫 채널(캐릭터 정보)을 만든다.
이름 규칙은 naming.py 에 있고, 봇이 켜질 때와 1시간마다 기존 카테고리/채널에도 소급 적용한다(sync_task.py).
"""

from discord.ext.commands import Bot

from .listeners import LobbyGuide
from .sync_task import ChannelNameSync
from .ui.guide import RegisterView


async def setup(bot: Bot) -> None:
    # 버튼이 봇 재시작 후에도 동작하도록 고정 custom_id 로 등록한다.
    bot.add_view(RegisterView())
    await bot.add_cog(LobbyGuide(bot))
    await bot.add_cog(ChannelNameSync(bot))
