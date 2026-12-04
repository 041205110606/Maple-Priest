import os
from dataclasses import dataclass

from dotenv import load_dotenv

# 봇 전용 서버(메이플 키우기)의 기본값. .env 에 해당 줄이 없으면 이 값을 쓴다.
# .env 에 `이름=` 처럼 값을 비워 두면 그 기능을 끈다.
DEFAULTS = {
    "GUILD_ID": 1578286451563565066,
    "LOBBY_CHANNEL_ID": 1578286530013691945,
    "USAGE_CHANNEL_ID": 1578305194884861962,
    "ADMIN_CHANNEL_ID": 1578329880712708156,
}


@dataclass(frozen=True)
class Config:
    discord_token: str
    guild_id: int | None
    lobby_channel_id: int | None
    usage_channel_id: int | None = None
    admin_channel_id: int | None = None


def _id(name: str) -> int | None:
    value = os.getenv(name)
    if value is None:
        return DEFAULTS.get(name)
    value = value.strip()
    return int(value) if value else None


def load_config() -> Config:
    load_dotenv()

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise RuntimeError("DISCORD_TOKEN 환경 변수가 설정되지 않았습니다. .env 파일을 확인하세요.")

    return Config(
        discord_token=token,
        guild_id=_id("GUILD_ID"),
        lobby_channel_id=_id("LOBBY_CHANNEL_ID"),
        usage_channel_id=_id("USAGE_CHANNEL_ID"),
        admin_channel_id=_id("ADMIN_CHANNEL_ID"),
    )
