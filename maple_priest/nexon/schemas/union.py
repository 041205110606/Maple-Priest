"""메이플스토리 유니온 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/union.yaml
문서: docs/nexon-openapi/maplestory/union.md

엔드포인트 응답 모델: Union, UnionArtifact, UnionChampion, UnionRaider
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['Union', 'UnionRaider', 'UnionRaiderUnionStateStatPreset', 'UnionRaiderUnionInnerStat', 'UnionRaiderUnionBlock', 'UnionRaiderUnionBlockBlockControlPoint', 'UnionRaiderUnionRaiderPreset1', 'UnionArtifact', 'UnionArtifactUnionArtifactEffect', 'UnionArtifactUnionArtifactCrystal', 'UnionChampion', 'UnionChampionUnionChampion', 'UnionChampionUnionChampionChampionBadgeInfo']


@dataclass(kw_only=True)
class Union(ApiModel):
    """유니온 정보 조회 응답 (/maplestory/v1/user/union)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    union_level: int | None = None  # 유니온 레벨
    union_grade: str | None = None  # 유니온 등급
    union_artifact_level: int | None = None  # 아티팩트 레벨
    union_artifact_exp: int | None = None  # 보유 아티팩트 경험치
    union_artifact_point: int | None = None  # 보유 아티팩트 포인트


@dataclass(kw_only=True)
class UnionRaider(ApiModel):
    """유니온 공격대 정보 조회 응답 (/maplestory/v1/user/union-raider)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    union_raider_stat: list[str] = field(default_factory=list)  # 유니온 공격대원 효과
    union_state_stat: list[str] = field(default_factory=list)  # 적용 중인 유니온 스탯 효과
    union_state_stat_preset: list[UnionRaiderUnionStateStatPreset] = field(default_factory=list)  # 프리셋 별 유니온 스탯 효과
    union_max_point: int | None = None  # 총 유니온 포인트
    union_occupied_stat: list[str] = field(default_factory=list)  # 유니온 공격대 점령 효과
    union_inner_stat: list[UnionRaiderUnionInnerStat] = field(default_factory=list)  # 유니온 공격대 배치
    union_block: list[UnionRaiderUnionBlock] = field(default_factory=list)  # 유니온 블록 정보
    use_preset_no: int | None = None  # 적용 중인 프리셋 번호
    union_raider_preset_1: UnionRaiderUnionRaiderPreset1 | None = None  # 유니온 프리셋 1번 정보
    union_raider_preset_2: UnionRaiderUnionRaiderPreset1 | None = None  # 유니온 프리셋 2번 정보
    union_raider_preset_3: UnionRaiderUnionRaiderPreset1 | None = None  # 유니온 프리셋 3번 정보
    union_raider_preset_4: UnionRaiderUnionRaiderPreset1 | None = None  # 유니온 프리셋 4번 정보
    union_raider_preset_5: UnionRaiderUnionRaiderPreset1 | None = None  # 유니온 프리셋 5번 정보


@dataclass(kw_only=True)
class UnionRaiderUnionStateStatPreset(ApiModel):
    """UnionRaiderUnionStateStatPreset"""
    preset_no: int | None = None  # 프리셋 번호
    union_state_stat: list[str] = field(default_factory=list)  # 유니온 스탯 효과


@dataclass(kw_only=True)
class UnionRaiderUnionInnerStat(ApiModel):
    """UnionRaiderUnionInnerStat"""
    stat_field_id: str | None = None  # 공격대 배치 위치 (11시 방향부터 시계 방향 순서대로 0~7)
    stat_field_effect: str | None = None  # 해당 지역 점령 효과


@dataclass(kw_only=True)
class UnionRaiderUnionBlock(ApiModel):
    """UnionRaiderUnionBlock"""
    block_type: str | None = None  # 블록 모양 (전사, 마법사, 궁수, 도적, 해적, 메이플m, 하이브리드)
    block_class: str | None = None  # 블록 해당 캐릭터 직업
    block_level: str | None = None  # 블록 해당 캐릭터 레벨
    block_control_point: UnionRaiderUnionBlockBlockControlPoint | None = None  # 블록 기준점 좌표
    block_position: list[UnionRaiderUnionBlockBlockControlPoint] = field(default_factory=list)  # 블록이 차지하고 있는 영역 좌표들 (null:미 배치 시)


@dataclass(kw_only=True)
class UnionRaiderUnionBlockBlockControlPoint(ApiModel):
    """블록 기준점 좌표"""
    x: int | None = None  # 블록 기준점 X좌표
    y: int | None = None  # 블록 기준점 Y좌표


@dataclass(kw_only=True)
class UnionRaiderUnionRaiderPreset1(ApiModel):
    """유니온 프리셋 1번 정보"""
    union_raider_stat: list[str] = field(default_factory=list)  # 유니온 공격대원 효과
    union_occupied_stat: list[str] = field(default_factory=list)  # 유니온 공격대 점령 효과
    union_inner_stat: list[UnionRaiderUnionInnerStat] = field(default_factory=list)  # 유니온 공격대 배치
    union_block: list[UnionRaiderUnionBlock] = field(default_factory=list)  # 유니온 블록 정보


@dataclass(kw_only=True)
class UnionArtifact(ApiModel):
    """유니온 아티팩트 정보 조회 응답 (/maplestory/v1/user/union-artifact)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    union_artifact_effect: list[UnionArtifactUnionArtifactEffect] = field(default_factory=list)  # 아티팩트 효과 정보
    union_artifact_crystal: list[UnionArtifactUnionArtifactCrystal] = field(default_factory=list)  # 아티팩트 크리스탈 정보
    union_artifact_remain_ap: int | None = None  # 잔여 아티팩트 AP


@dataclass(kw_only=True)
class UnionArtifactUnionArtifactEffect(ApiModel):
    """UnionArtifactUnionArtifactEffect"""
    name: str | None = None  # 아티팩트 효과 명
    level: int | None = None  # 아티팩트 효과 레벨


@dataclass(kw_only=True)
class UnionArtifactUnionArtifactCrystal(ApiModel):
    """UnionArtifactUnionArtifactCrystal"""
    name: str | None = None  # 아티팩트 크리스탈 명
    validity_flag: str | None = None  # 능력치 유효 여부 (0:유효, 1:유효하지 않음)
    date_expire: str | None = None  # 능력치 유효 기간 (expired:만료, null:무제한) (KST)
    level: int | None = None  # 아티팩트 크리스탈 등급
    crystal_option_name_1: str | None = None  # 아티팩트 크리스탈 첫 번째 옵션 명
    crystal_option_name_2: str | None = None  # 아티팩트 크리스탈 두 번째 옵션 명
    crystal_option_name_3: str | None = None  # 아티팩트 크리스탈 세 번째 옵션 명


@dataclass(kw_only=True)
class UnionChampion(ApiModel):
    """유니온 챔피언 정보 조회 응답 (/maplestory/v1/user/union-champion)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    union_champion: list[UnionChampionUnionChampion] = field(default_factory=list)  # 유니온 챔피언 정보
    champion_badge_total_info: list[UnionChampionUnionChampionChampionBadgeInfo] = field(default_factory=list)  # 챔피언 휘장 효과


@dataclass(kw_only=True)
class UnionChampionUnionChampion(ApiModel):
    """UnionChampionUnionChampion"""
    champion_name: str | None = None  # 유니온 챔피언 캐릭터 명
    champion_slot: int | None = None  # 유니온 챔피언 슬롯
    champion_grade: str | None = None  # 유니온 챔피언 등급
    champion_class: str | None = None  # 유니온 챔피언 캐릭터의 직업
    champion_badge_info: list[UnionChampionUnionChampionChampionBadgeInfo] = field(default_factory=list)  # 유니온 챔피언 휘장 정보


@dataclass(kw_only=True)
class UnionChampionUnionChampionChampionBadgeInfo(ApiModel):
    """UnionChampionUnionChampionChampionBadgeInfo"""
    stat: str | None = None  # 유니온 챔피언 휘장 정보
