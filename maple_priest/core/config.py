import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    discord_token: str
    dev_guild_id: int | None


def load_config() -> Config:
    load_dotenv()

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise RuntimeError("DISCORD_TOKEN 환경 변수가 설정되지 않았습니다. .env 파일을 확인하세요.")

    guild_id = os.getenv("DEV_GUILD_ID", "").strip()
    return Config(
        discord_token=token,
        dev_guild_id=int(guild_id) if guild_id else None,
    )
