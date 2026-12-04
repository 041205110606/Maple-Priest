"""시간대별 봇 프로필 사진 일정.

모든 시간은 한국 표준시(Asia/Seoul) 기준이다.

- 평일 06:00 ~ 09:00 → 3번 (빨강)
- 평일 09:00 ~ 18:00 → 2번 (파랑)
- 평일 18:00 ~ 21:00 → 4번 (검정)
- 평일 21:00 ~ 다음 날 06:00, 주말 → 1번 (초록)
"""

import json
import logging
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

log = logging.getLogger(__name__)

KST = ZoneInfo("Asia/Seoul")

ROOT_DIR = Path(__file__).resolve().parent.parent
AVATAR_DIR = ROOT_DIR / "assets" / "avatars"
STATE_FILE = ROOT_DIR / "data" / "avatar_state.json"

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


def read_avatar(number: int) -> bytes:
    return (AVATAR_DIR / AVATAR_FILES[number]).read_bytes()


def load_applied() -> int | None:
    """마지막으로 처리한 일정상의 사진 번호. 기록이 없으면 None."""
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))["applied"]
    except FileNotFoundError:
        return None
    except (ValueError, KeyError, TypeError):
        log.warning("%s 파일을 읽지 못해 무시합니다.", STATE_FILE)
        return None


def save_applied(number: int) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps({"applied": number}), encoding="utf-8")
