"""메이플스토리 확률 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/history.yaml
문서: docs/nexon-openapi/maplestory/history.md

엔드포인트 응답 모델: CubeHistory, PotentialHistory, SoulPotentialHistory, StarforceHistory, User
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['User', 'StarforceHistory', 'StarforceHistoryStarforceHistory', 'StarforceHistoryStarforceHistoryStarforceEventList', 'PotentialHistory', 'PotentialHistoryPotentialHistory', 'PotentialHistoryPotentialHistoryBeforePotentialOption', 'CubeHistory', 'CubeHistoryCubeHistory', 'SoulPotentialHistory', 'SoulPotentialHistorySoulPotentialHistory']


@dataclass(kw_only=True)
class User(ApiModel):
    """계정 식별자(ouid) 조회 (구 API KEY 사용) 응답 (/maplestory/legacy/ouid)"""
    ouid: str | None = None  # 유저식별자


@dataclass(kw_only=True)
class StarforceHistory(ApiModel):
    """스타포스 강화 결과 조회 응답 (/maplestory/v1/history/starforce)"""
    count: float | None = None  # 결과 건 수
    next_cursor: str | None = None  # 페이징 처리를 위한 cursor
    starforce_history: list[StarforceHistoryStarforceHistory] = field(default_factory=list)  # 스타포스 히스토리


@dataclass(kw_only=True)
class StarforceHistoryStarforceHistory(ApiModel):
    """StarforceHistoryStarforceHistory"""
    id: str | None = None  # 스타포스 히스토리 식별자
    item_upgrade_result: str | None = None  # 강화 시도 결과
    before_starforce_count: int | None = None  # 강화 시도 전 스타포스 수치
    after_starforce_count: int | None = None  # 강화 시도 후 스타포스 수치
    starcatch_result: str | None = None  # 스타 캐치
    superior_item_flag: str | None = None  # 슈페리얼 장비
    destroy_defence: str | None = None  # 파괴 방지
    chance_time: str | None = None  # 찬스 타임
    event_field_flag: str | None = None  # 파괴 방지 필드 이벤트
    upgrade_item: str | None = None  # 사용 주문서 및 특수 재화 명
    protect_shield: str | None = None  # 프로텍트 실드
    bonus_stat_upgrade: str | None = None  # 보너스 스탯 부여 아이템 여부
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    target_item: str | None = None  # 대상 장비 아이템 명
    date_create: str | None = None  # 강화 일시 (KST)
    starforce_event_list: list[StarforceHistoryStarforceHistoryStarforceEventList] = field(default_factory=list)  # 진행 중인 스타포스 강화 이벤트 정보


@dataclass(kw_only=True)
class StarforceHistoryStarforceHistoryStarforceEventList(ApiModel):
    """StarforceHistoryStarforceHistoryStarforceEventList"""
    success_rate: str | None = None  # 이벤트 성공 확률
    destroy_decrease_rate: str | None = None  # 이벤트 파괴 확률 감소율
    cost_discount_rate: str | None = None  # 이벤트 비용 할인율
    plus_value: str | None = None  # 이벤트 강화 수치 가중값
    starforce_event_range: str | None = None  # 이벤트 적용 강화 시도 가능한 n성 범위
    recovery_cost_discount_rate: str | None = None  # 흔적 복구 비용 할인율


@dataclass(kw_only=True)
class PotentialHistory(ApiModel):
    """잠재능력 재설정 이용 결과 조회 응답 (/maplestory/v1/history/potential)"""
    count: float | None = None  # 결과 건 수
    next_cursor: str | None = None  # 페이징 처리를 위한 cursor
    potential_history: list[PotentialHistoryPotentialHistory] = field(default_factory=list)  # 잠재능력 재설정 히스토리


@dataclass(kw_only=True)
class PotentialHistoryPotentialHistory(ApiModel):
    """PotentialHistoryPotentialHistory"""
    id: str | None = None  # 잠재능력 재설정 히스토리 식별자
    character_name: str | None = None  # 캐릭터 명
    date_create: str | None = None  # 사용 일시 (KST)
    potential_type: str | None = None  # 대상 잠재능력 타입 (잠재능력, 에디셔널 잠재능력)
    item_upgrade_result: str | None = None  # 사용 결과
    miracle_time_flag: str | None = None  # 미라클 타임 적용 여부
    item_equipment_part: str | None = None  # 장비 분류
    item_level: float | None = None  # 장비 레벨
    target_item: str | None = None  # 잠재능력 재설정 장비 명
    potential_option_grade: str | None = None  # 잠재능력 등급
    additional_potential_option_grade: str | None = None  # 에디셔널 잠재능력 등급
    upgrade_guarantee: bool | None = None  # 천장에 도달하여 확정 등급 상승한 여부
    upgrade_guarantee_count: float | None = None  # 현재까지 쌓은 스택
    before_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 전 잠재능력 옵션
    before_additional_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 전 에디셔널 잠재능력 옵션
    after_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 후 잠재능력 옵션
    after_additional_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 후 에디셔널 잠재능력 옵션


@dataclass(kw_only=True)
class PotentialHistoryPotentialHistoryBeforePotentialOption(ApiModel):
    """PotentialHistoryPotentialHistoryBeforePotentialOption"""
    value: str | None = None  # 옵션 명
    grade: str | None = None  # 옵션 등급


@dataclass(kw_only=True)
class CubeHistory(ApiModel):
    """큐브 및 특수 재화 사용 결과 조회 응답 (/maplestory/v1/history/cube)"""
    count: float | None = None  # 결과 건 수
    next_cursor: str | None = None  # 페이징 처리를 위한 cursor
    cube_history: list[CubeHistoryCubeHistory] = field(default_factory=list)  # 큐브 및 특수 재화 히스토리


@dataclass(kw_only=True)
class CubeHistoryCubeHistory(ApiModel):
    """CubeHistoryCubeHistory"""
    id: str | None = None  # 큐브 및 특수 재화 히스토리 식별자
    character_name: str | None = None  # 캐릭터 명
    date_create: str | None = None  # 사용 일시 (KST)
    cube_type: str | None = None  # 사용 큐브 및 특수 재화
    item_upgrade_result: str | None = None  # 사용 결과
    miracle_time_flag: str | None = None  # 미라클 타임 적용 여부
    item_equipment_part: str | None = None  # 장비 분류
    item_level: float | None = None  # 장비 레벨
    target_item: str | None = None  # 큐브 및 특수 재화 사용한 장비
    potential_option_grade: str | None = None  # 잠재능력 등급
    additional_potential_option_grade: str | None = None  # 에디셔널 잠재능력 등급
    upgrade_guarantee: bool | None = None  # 천장에 도달하여 확정 등급 상승한 여부
    upgrade_guarantee_count: float | None = None  # 현재까지 쌓은 스택
    before_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 전 잠재능력 옵션
    before_additional_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 전 에디셔널 잠재능력 옵션
    after_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 후 잠재능력 옵션
    after_additional_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 후 에디셔널 잠재능력 옵션


@dataclass(kw_only=True)
class SoulPotentialHistory(ApiModel):
    """소울 잠재능력 재설정 이용 결과 조회 응답 (/maplestory/v1/history/soul-potential)"""
    count: float | None = None  # 결과 건 수
    next_cursor: str | None = None  # 페이징 처리를 위한 cursor
    soul_potential_history: list[SoulPotentialHistorySoulPotentialHistory] = field(default_factory=list)  # 소울 잠재능력 재설정 히스토리


@dataclass(kw_only=True)
class SoulPotentialHistorySoulPotentialHistory(ApiModel):
    """SoulPotentialHistorySoulPotentialHistory"""
    id: str | None = None  # 소울 잠재능력 재설정 히스토리 식별자
    character_name: str | None = None  # 캐릭터 명
    date_create: str | None = None  # 사용 일시 (KST)
    item_upgrade_result: str | None = None  # 사용 결과
    miracle_time_flag: str | None = None  # 미라클 타임 적용 여부
    soul_potential_amplified_grade: int | None = None  # 소울 증폭 단계
    target_item: str | None = None  # 소울 잠재능력 재설정 장비 명
    soul_potential_grade: str | None = None  # 소울 잠재능력 등급
    upgrade_guarantee: bool | None = None  # 천장에 도달하여 확정 등급 상승한 여부
    upgrade_guarantee_count: float | None = None  # 현재까지 쌓은 스택
    before_soul_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 전 소울 잠재능력 옵션
    after_soul_potential_option: list[PotentialHistoryPotentialHistoryBeforePotentialOption] = field(default_factory=list)  # 사용 후 소울 잠재능력 옵션
