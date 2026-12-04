import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    discord_token: str
    guild_id: int | None
    lobby_channel_id: int | None
    usage_channel_id: int | None = None
    admin_channel_id: int | None = None


def _optional_int(name: str) -> int | None:
    value = os.getenv(name, "").strip()
    return int(value) if value else None


def load_config() -> Config:
    load_dotenv()

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise RuntimeError("DISCORD_TOKEN 환경 변수가 설정되지 않았습니다. .env 파일을 확인하세요.")

    return Config(
        discord_token=token,
        guild_id=_optional_int("GUILD_ID"),
        lobby_channel_id=_optional_int("LOBBY_CHANNEL_ID"),
        usage_channel_id=_optional_int("USAGE_CHANNEL_ID"),
        admin_channel_id=_optional_int("ADMIN_CHANNEL_ID"),
    )
