"""관리자 채널 상태 저장 (data/admin_panel.json).

마지막 확인/업데이트 시각, 마지막으로 알린 버전, 상태 메시지 ID 를 기억해서
봇을 재시작해도 같은 [신규 업데이트] 를 다시 올리지 않고 상태 메시지를 이어서 쓴다.
"""

import json
import logging
from dataclasses import asdict, dataclass, field, fields
from datetime import datetime
from pathlib import Path

from ...core.paths import DATA_DIR

log = logging.getLogger(__name__)

STATE_FILE = DATA_DIR / "admin_panel.json"
_TIME_FIELDS = ("last_checked_at", "last_updated_at")


@dataclass
class PanelState:
    announced_version: str | None = None    # [신규 업데이트] 로 알린 마지막 버전
    board_message_id: int | None = None     # 상태 메시지 ID
    last_checked_at: datetime | None = None
    last_check_trigger: str | None = None
    last_check_actor_id: int | None = None
    last_check_errors: list[str] = field(default_factory=list)
    last_updated_at: datetime | None = None
    last_update_kinds: list[str] = field(default_factory=list)

    def save(self, path: Path | None = None) -> None:
        path = path or STATE_FILE
        data = asdict(self)
        for name in _TIME_FIELDS:
            if data[name] is not None:
                data[name] = data[name].isoformat()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path | None = None) -> "PanelState":
        path = path or STATE_FILE
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            known = {f.name for f in fields(cls)}
            data = {k: v for k, v in data.items() if k in known}
            for name in _TIME_FIELDS:
                if data.get(name):
                    data[name] = datetime.fromisoformat(data[name])
            return cls(**data)
        except FileNotFoundError:
            return cls()
        except (ValueError, TypeError):
            log.warning("%s 파일을 읽지 못해 새로 시작합니다.", path)
            return cls()
