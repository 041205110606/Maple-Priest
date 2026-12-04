"""마지막으로 처리한 일정상의 프로필 사진 번호를 파일에 저장한다.

봇을 재시작해도 같은 사진을 다시 올리지 않기 위해 쓴다.
"""

import json
import logging

from .schedule import ROOT_DIR

log = logging.getLogger(__name__)

STATE_FILE = ROOT_DIR / "data" / "avatar_state.json"


def load_applied() -> int | None:
    """기록이 없거나 읽을 수 없으면 None."""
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
