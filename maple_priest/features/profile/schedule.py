"""시간대별 봇 프로필 사진 일정과 이미지 파일.

모든 시간은 한국 표준시(Asia/Seoul) 기준이다.

- 평일 06:00 ~ 09:00 → 3번 (빨강)
- 평일 09:00 ~ 18:00 → 2번 (파랑)
- 평일 18:00 ~ 21:00 → 4번 (검정)
- 평일 21:00 ~ 다음 날 06:00, 주말 → 1번 (초록)
"""

from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")

ROOT_DIR = Path(__file__).resolve().parents[3]  # 저장소 최상위 폴더
AVATAR_DIR = ROOT_DIR / "assets" / "avatars"

AVATAR_FILES = {
    1: "1_green.png",
    2: "2_blue.png",
    3: "3_red.png",
    4: "4_black.png",
}


def avatar_for(now: datetime) -> int:
    """주어진 시각에 사용할 프로필 사진 번호를 돌려준다."""
    now = now.astimezone(KST)
    if now.weekday() >= 5:  # 토, 일
        return 1

    t = now.time()
    if time(6) <= t < time(9):
        return 3
    if time(9) <= t < time(18):
        return 2
    if time(18) <= t < time(21):
        return 4
    return 1


def current_avatar() -> int:
    return avatar_for(datetime.now(KST))


def read_avatar(number: int) -> bytes:
    return (AVATAR_DIR / AVATAR_FILES[number]).read_bytes()
