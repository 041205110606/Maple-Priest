"""캐릭터 카테고리/채널 이름 규칙.

새로 만들 때(channels.py)와 이미 만든 것을 규칙에 맞게 고칠 때(sync.py) 같은 규칙을 쓴다.
규칙을 바꾸면 봇이 켜질 때와 1시간마다 기존 카테고리/채널에도 소급 적용된다.
"""

import discord

CATEGORY_NAME_MAX = 100  # 디스코드 채널/카테고리 이름 최대 길이

# 정보 채널 이름 "캐릭터 정보". 텍스트 채널 이름에는 공백을 쓸 수 없어 디스코드가 '-'로 바꾸므로,
# 처음부터 바뀐 모양으로 써서 비교할 때 어긋나지 않게 한다.
INFO_CHANNEL_NAME = "캐릭터-정보"


def category_name(member: discord.Member, character_name: str) -> str:
    """서버 이름(서버 별명 → 표시 이름 → 아이디 순)-캐릭터명"""
    return f"{member.display_name.strip()}-{character_name}"[:CATEGORY_NAME_MAX]
