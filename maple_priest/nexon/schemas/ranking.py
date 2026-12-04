"""메이플스토리 랭킹 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/ranking.yaml
문서: docs/nexon-openapi/maplestory/ranking.md

엔드포인트 응답 모델: AchievementRanking, DojangRanking, GuildRanking, OverallRanking, TheSeedRanking, UnionRanking
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['OverallRanking', 'OverallRankingRanking', 'UnionRanking', 'UnionRankingRanking', 'GuildRanking', 'GuildRankingRanking', 'DojangRanking', 'DojangRankingRanking', 'TheSeedRanking', 'TheSeedRankingRanking', 'AchievementRanking', 'AchievementRankingRanking']


@dataclass(kw_only=True)
class OverallRanking(ApiModel):
    """종합 랭킹 정보 조회 응답 (/maplestory/v1/ranking/overall)"""
    ranking: list[OverallRankingRanking] = field(default_factory=list)  # 종합 랭킹 정보


@dataclass(kw_only=True)
class OverallRankingRanking(ApiModel):
    """OverallRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 종합 랭킹 순위
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    class_name: str | None = None  # 직업 명
    sub_class_name: str | None = None  # 전직 직업 명
    character_level: int | None = None  # 캐릭터 레벨
    character_exp: int | None = None  # 캐릭터 경험치
    character_popularity: int | None = None  # 캐릭터 인기도
    character_guildname: str | None = None  # 길드 명


@dataclass(kw_only=True)
class UnionRanking(ApiModel):
    """유니온 랭킹 정보 조회 응답 (/maplestory/v1/ranking/union)"""
    ranking: list[UnionRankingRanking] = field(default_factory=list)  # 유니온 랭킹 정보


@dataclass(kw_only=True)
class UnionRankingRanking(ApiModel):
    """UnionRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 유니온 랭킹 순위
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    class_name: str | None = None  # 직업 명
    sub_class_name: str | None = None  # 전직 직업 명
    union_level: int | None = None  # 유니온 레벨
    union_power: int | None = None  # 유니온 파워


@dataclass(kw_only=True)
class GuildRanking(ApiModel):
    """길드 랭킹 정보 조회 응답 (/maplestory/v1/ranking/guild)"""
    ranking: list[GuildRankingRanking] = field(default_factory=list)  # 길드 랭킹 정보


@dataclass(kw_only=True)
class GuildRankingRanking(ApiModel):
    """GuildRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 길드 랭킹 순위
    guild_name: str | None = None  # 길드 명
    world_name: str | None = None  # 월드 명
    guild_level: int | None = None  # 길드 레벨
    guild_master_name: str | None = None  # 길드 마스터 캐릭터 명
    guild_mark: str | None = None  # 길드 마크
    guild_point: int | None = None  # 길드 포인트


@dataclass(kw_only=True)
class DojangRanking(ApiModel):
    """무릉도장 랭킹 정보 조회 응답 (/maplestory/v1/ranking/dojang)"""
    ranking: list[DojangRankingRanking] = field(default_factory=list)  # 무릉도장 랭킹 정보


@dataclass(kw_only=True)
class DojangRankingRanking(ApiModel):
    """DojangRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 무릉도장 랭킹 순위
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    class_name: str | None = None  # 직업 명
    sub_class_name: str | None = None  # 전직 직업 명
    character_level: int | None = None  # 캐릭터 레벨
    dojang_floor: int | None = None  # 무릉도장 구간
    dojang_time_record: int | None = None  # 무릉도장 클리어 시간 기록 (초 단위)


@dataclass(kw_only=True)
class TheSeedRanking(ApiModel):
    """더 시드 랭킹 정보 조회 응답 (/maplestory/v1/ranking/theseed)"""
    ranking: list[TheSeedRankingRanking] = field(default_factory=list)  # 더 시드 랭킹 정보


@dataclass(kw_only=True)
class TheSeedRankingRanking(ApiModel):
    """TheSeedRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 더 시드 랭킹 순위
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    class_name: str | None = None  # 직업 명
    sub_class_name: str | None = None  # 전직 직업 명
    character_level: int | None = None  # 캐릭터 레벨
    theseed_floor: int | None = None  # 더 시드 도달 층
    theseed_time_record: int | None = None  # 더 시드 클리어 시간 기록 (초 단위)


@dataclass(kw_only=True)
class AchievementRanking(ApiModel):
    """업적 랭킹 정보 조회 응답 (/maplestory/v1/ranking/achievement)"""
    ranking: list[AchievementRankingRanking] = field(default_factory=list)  # 업적 랭킹 정보


@dataclass(kw_only=True)
class AchievementRankingRanking(ApiModel):
    """AchievementRankingRanking"""
    date: str | None = None  # 랭킹 업데이트 일자 (KST)
    ranking: int | None = None  # 업적 랭킹 순위
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    class_name: str | None = None  # 직업 명
    sub_class_name: str | None = None  # 전직 직업 명
    trophy_grade: str | None = None  # 업적 등급
    trophy_score: int | None = None  # 업적 점수
