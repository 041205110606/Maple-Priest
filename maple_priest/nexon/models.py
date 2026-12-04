"""Nexon Open API 응답 모델."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CharacterBasic:
    """/maplestory/v1/character/basic 응답 중 봇에서 쓰는 값."""

    character_name: str
    world_name: str
    character_class: str
    character_level: int
    character_image: str | None
    character_guild_name: str | None

    @classmethod
    def from_api(cls, data: dict) -> "CharacterBasic":
        return cls(
            character_name=data["character_name"],
            world_name=data.get("world_name") or "-",
            character_class=data.get("character_class") or "-",
            character_level=int(data.get("character_level") or 0),
            character_image=data.get("character_image") or None,
            character_guild_name=data.get("character_guild_name") or None,
        )
