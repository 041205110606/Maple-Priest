"""사용 방법 안내 내용.

기능이 추가되거나 바뀌면 여기를 고치고 GUIDE_UPDATED 날짜도 바꾼다.
봇이 다음에 켜질 때 사용 방법 채널의 메시지 임베드가 이 내용으로 수정된다.
"""

import discord

from ...core.style import EMBED_COLOR

GUIDE_UPDATED = "2026-12-04"
API_KEY_SITE = "https://openapi.nexon.com"


def _channel(channel_id: int | None, fallback: str) -> str:
    return f"<#{channel_id}>" if channel_id else fallback


def build_usage_embed(lobby_channel_id: int | None) -> discord.Embed:
    lobby = _channel(lobby_channel_id, "로비")
    embed = discord.Embed(
        title="📖 사용 방법",
        description=(
            "메이플스토리 캐릭터 정보를 기록하는 봇입니다.\n"
            "새 기능이 추가되거나 바뀌면 이 안내도 함께 업데이트됩니다."
        ),
        color=EMBED_COLOR,
    )
    embed.add_field(
        name="1️⃣ Open API Key 발급",
        value=(
            f"• [Nexon Open API]({API_KEY_SITE})에 넥슨 ID로 로그인합니다.\n"
            "• **애플리케이션 등록**에서 메이플스토리를 선택해 애플리케이션을 만듭니다.\n"
            "• **애플리케이션 목록 → 애플리케이션 상세**에서 API Key를 복사합니다."
        ),
        inline=False,
    )
    embed.add_field(
        name="2️⃣ 캐릭터 등록",
        value=(
            f"• {lobby} 채널의 **📝 캐릭터 등록** 버튼을 누릅니다.\n"
            "• **캐릭터명**과 **Open API Key**를 입력합니다.\n"
            "• 봇이 보여주는 캐릭터가 맞으면 3분 안에 **맞아요**를 누릅니다.\n"
            "• 본인 전용 카테고리 `서버이름-캐릭터명`과 `캐릭터-정보` 채널이 만들어집니다."
        ),
        inline=False,
    )
    embed.add_field(
        name="📌 알아두기",
        value=(
            "• 캐릭터 카테고리는 **본인과 관리자만** 볼 수 있습니다.\n"
            "• 한 사람이 여러 캐릭터를 등록할 수 있지만, 캐릭터 하나는 한 사람만 등록할 수 있습니다.\n"
            "• 서버 별명을 바꾸면 1시간 안에 카테고리 이름도 바뀝니다.\n"
            "• 등록 결과와 오류 안내는 본인에게만 보입니다.\n"
            "• 입력한 API Key는 캐릭터 정보 조회에만 사용됩니다.\n"
            "• 캐릭터를 찾을 수 없다고 나오면 캐릭터명을 확인하세요. "
            "2023년 12월 21일 이후 접속 기록이 없는 캐릭터는 조회되지 않을 수 있습니다."
        ),
        inline=False,
    )
    embed.add_field(
        name="🛠️ 관리자 명령어",
        value=(
            "• `/프로필 사진변경` — 봇 프로필 사진 변경 (다음 시간대가 시작될 때까지 유지)\n"
            "• `/프로필 사진초기화` — 지금 시간대의 프로필 사진으로 되돌리기\n"
            "관리자가 아니면 명령어 목록에 보이지 않습니다."
        ),
        inline=False,
    )
    embed.add_field(
        name="🕘 봇 프로필 사진",
        value=(
            "평일 06~09시 빨강 · 09~18시 파랑 · 18~21시 검정\n"
            "평일 21시 이후와 주말은 초록 사진으로 바뀝니다."
        ),
        inline=False,
    )
    embed.add_field(
        name="❓ 문의",
        value="사용 중 문제가 생기면 관리자에게 문의해 주세요.",
        inline=False,
    )
    embed.set_footer(text=f"마지막 업데이트: {GUIDE_UPDATED}")
    return embed
