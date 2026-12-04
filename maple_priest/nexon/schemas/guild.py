"""메이플스토리 길드 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/guild.yaml
문서: docs/nexon-openapi/maplestory/guild.md

엔드포인트 응답 모델: Guild, GuildBasic
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['Guild', 'GuildBasic', 'GuildBasicGuildSkill']


@dataclass(kw_only=True)
class Guild(ApiModel):
    """길드 식별자(oguild_id) 정보 조회 응답 (/maplestory/v1/guild/id)"""
    oguild_id: str | None = None  # 길드 식별자


@dataclass(kw_only=True)
class GuildBasic(ApiModel):
    """기본 정보 조회 응답 (/maplestory/v1/guild/basic)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    world_name: str | None = None  # 월드 명
    guild_name: str | None = None  # 길드 명
    guild_level: int | None = None  # 길드 레벨
    guild_fame: int | None = None  # 길드 명성치
    guild_point: int | None = None  # 길드 포인트(GP)
    guild_master_name: str | None = None  # 길드 마스터 캐릭터 명
    guild_member_count: int | None = None  # 길드 캐릭터 전체 수
    guild_user_count: int | None = None  # 길드원 수
    guild_member: list[str] = field(default_factory=list)  # 길드원 목록
    guild_skill: list[GuildBasicGuildSkill] = field(default_factory=list)  # 길드 스킬 목록
    guild_noblesse_skill: list[GuildBasicGuildSkill] = field(default_factory=list)  # 노블레스 스킬 목록


@dataclass(kw_only=True)
class GuildBasicGuildSkill(ApiModel):
    """GuildBasicGuildSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: int | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 레벨 별 효과
    skill_icon: str | None = None  # 스킬 아이콘
