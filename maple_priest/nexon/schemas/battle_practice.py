"""메이플스토리 연무장 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/battle_practice.yaml
문서: docs/nexon-openapi/maplestory/battle_practice.md

엔드포인트 응답 모델: BattlePracticeCharacterInfo, BattlePracticeResult, ReplayId, SkillTimeline
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['ReplayId', 'ReplayIdReplayList', 'BattlePracticeResult', 'BattlePracticeResultSkillStatistic', 'SkillTimeline', 'SkillTimelineSkillTimeline', 'BattlePracticeCharacterInfo', 'BattlePracticeCharacterInfoBasicObject', 'BattlePracticeCharacterInfoStatObject', 'BattlePracticeCharacterInfoStatObjectBasicStatObject', 'BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat', 'BattlePracticeCharacterInfoStatObjectSymbolStatObject', 'BattlePracticeCharacterInfoStatObjectSymbolStatObjectSymbol', 'BattlePracticeCharacterInfoStatObjectOtherStatObject', 'BattlePracticeCharacterInfoStatObjectOtherStatObjectOtherStat', 'BattlePracticeCharacterInfoHyperStatObject', 'BattlePracticeCharacterInfoHyperStatObjectHyperStat', 'BattlePracticeCharacterInfoPropensityObject', 'BattlePracticeCharacterInfoAbilityObject', 'BattlePracticeCharacterInfoAbilityObjectAbilityInfo', 'BattlePracticeCharacterInfoItemObject', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObject', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipment', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemExceptionalOption', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectTitle', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment', 'BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipmentItemExceptionalOption', 'BattlePracticeCharacterInfoItemObjectSetEffectObject', 'BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffect', 'BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffectSetEffectInfo', 'BattlePracticeCharacterInfoCashItemObject', 'BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase', 'BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption', 'BattlePracticeCharacterInfoCashItemObjectWorldShareMasterLabelBase', 'BattlePracticeCharacterInfoPetObject', 'BattlePracticeCharacterInfoPetObjectPet1Equipment', 'BattlePracticeCharacterInfoPetObjectPet1AutoSkill', 'BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment', 'BattlePracticeCharacterInfoPetObjectPetiteLunaPetSkill', 'BattlePracticeCharacterInfoSkillObject', 'BattlePracticeCharacterInfoSkillObjectCharacterSkill', 'BattlePracticeCharacterInfoLinkSkillObject', 'BattlePracticeCharacterInfoVMatrixObject', 'BattlePracticeCharacterInfoVMatrixObjectCharacterVCoreEquipment', 'BattlePracticeCharacterInfoHexaMatrixObject', 'BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObject', 'BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipment', 'BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipmentLinkedSkill', 'BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObject', 'BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore', 'BattlePracticeCharacterInfoRingReserveSkillObject', 'BattlePracticeCharacterInfoUnionRaiderObject', 'BattlePracticeCharacterInfoUnionArtifactObject', 'BattlePracticeCharacterInfoUnionArtifactObjectUnionArtifactEffect', 'BattlePracticeCharacterInfoUnionChampionObject', 'BattlePracticeCharacterInfoUnionChampionObjectChampionBadgeTotalInfo', 'BattlePracticeCharacterInfoGuildObject', 'BattlePracticeCharacterInfoGuildObjectGuildSkill']


@dataclass(kw_only=True)
class ReplayId(ApiModel):
    """연무장 리플레이 식별자 조회 응답 (/maplestory/v1/battle-practice/replay-id)"""
    replay_list: list[ReplayIdReplayList] = field(default_factory=list)  # 리플레이 목록


@dataclass(kw_only=True)
class ReplayIdReplayList(ApiModel):
    """ReplayIdReplayList"""
    period_no: int | None = None  # 기간 번호 (연무장 초기화 시마다 1씩 증가됩니다.)
    register_date: str | None = None  # 리플레이 등록 일시 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    replay_id: str | None = None  # 연무장 리플레이 고유 식별자


@dataclass(kw_only=True)
class BattlePracticeResult(ApiModel):
    """연무장 측정 결과 정보 조회 응답 (/maplestory/v1/battle-practice/result)"""
    register_date: str | None = None  # 리플레이 등록 일시 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    total_play_time: int | None = None  # 총 연무 시간 (ms)
    total_damage: int | None = None  # 총합 데미지
    total_dps: int | None = None  # 초당 평균 데미지
    end_type: str | None = None  # 종료 타입 (1:자동 종료, 2:수동 종료, 3:시간 초과, 9:기타 종료)
    like_count: int | None = None  # 리플레이 추천 수
    skill_statistic: list[BattlePracticeResultSkillStatistic] = field(default_factory=list)  # 스킬 단위 전투 분석 정보


@dataclass(kw_only=True)
class BattlePracticeResultSkillStatistic(ApiModel):
    """BattlePracticeResultSkillStatistic"""
    skill_name: str | None = None  # 스킬 명
    damage: int | None = None  # 누적 데미지
    damage_percent: str | None = None  # 데미지 점유율
    dps: int | None = None  # 초당 평균 데미지
    use_count: int | None = None  # 사용 횟수
    damage_per_use: int | None = None  # 1회당 평균 데미지
    attack_count: int | None = None  # 공격 횟수
    max_damage: int | None = None  # 최대 데미지(1타)
    min_damage: int | None = None  # 최소 데미지(1타)


@dataclass(kw_only=True)
class SkillTimeline(ApiModel):
    """연무장 스킬 사용 내역 조회 응답 (/maplestory/v1/battle-practice/skill-timeline)"""
    page_no: int | None = None  # 조회된 페이지 번호
    total_page_no: int | None = None  # 전체 페이지 번호
    skill_timeline: list[SkillTimelineSkillTimeline] = field(default_factory=list)  # 스킬 타임라인 정보


@dataclass(kw_only=True)
class SkillTimelineSkillTimeline(ApiModel):
    """SkillTimelineSkillTimeline"""
    elapse_time: int | None = None  # 연무 시작 후 경과 시간 (ms)
    skill_name: str | None = None  # 사용 스킬 명
    hexa_skill_specificity_flag: str | None = None  # 헥사 스킬 특성 여부 (0:그 외 스킬, 1:오리진 스킬, 2:어센트 스킬)
    sequence_name: str | None = None  # 시퀀스 명
    sequence_key: str | None = None  # 시퀀스 키


@dataclass(kw_only=True)
class BattlePracticeCharacterInfo(ApiModel):
    """연무장 입장 시 캐릭터 능력치 관련 정보 조회 응답 (/maplestory/v1/battle-practice/character-info)"""
    basic_object: BattlePracticeCharacterInfoBasicObject | None = None  # 기본 정보
    stat_object: BattlePracticeCharacterInfoStatObject | None = None  # 스탯 관련 정보
    hyper_stat_object: BattlePracticeCharacterInfoHyperStatObject | None = None  # 하이퍼 스탯 정보
    propensity_object: BattlePracticeCharacterInfoPropensityObject | None = None  # 성향 정보
    ability_object: BattlePracticeCharacterInfoAbilityObject | None = None  # 어빌리티 정보
    item_object: BattlePracticeCharacterInfoItemObject | None = None  # 장착 장비(캐시 장비 제외) 정보
    cash_item_object: BattlePracticeCharacterInfoCashItemObject | None = None  # 장착 캐시 장비 정보
    pet_object: BattlePracticeCharacterInfoPetObject | None = None  # 장착 펫 정보
    skill_object: BattlePracticeCharacterInfoSkillObject | None = None  # 스킬 정보
    link_skill_object: BattlePracticeCharacterInfoLinkSkillObject | None = None  # 링크 스킬 정보
    v_matrix_object: BattlePracticeCharacterInfoVMatrixObject | None = None  # V 매트릭스 정보
    hexa_matrix_object: BattlePracticeCharacterInfoHexaMatrixObject | None = None  # HEXA 매트릭스 정보
    ring_reserve_skill_object: BattlePracticeCharacterInfoRingReserveSkillObject | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 정보
    union_raider_object: BattlePracticeCharacterInfoUnionRaiderObject | None = None  # 유니온 공격대 정보
    union_artifact_object: BattlePracticeCharacterInfoUnionArtifactObject | None = None  # 유니온 아티팩트 정보
    union_champion_object: BattlePracticeCharacterInfoUnionChampionObject | None = None  # 유니온 챔피언 정보
    guild_object: BattlePracticeCharacterInfoGuildObject | None = None  # 길드 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoBasicObject(ApiModel):
    """기본 정보"""
    character_name: str | None = None  # 캐릭터 명
    character_level: int | None = None  # 캐릭터 레벨
    character_class: str | None = None  # 캐릭터 직업
    character_class_level: str | None = None  # 캐릭터 전직 차수
    character_image: str | None = None  # 캐릭터 이미지 URL


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObject(ApiModel):
    """스탯 관련 정보"""
    basic_stat_object: BattlePracticeCharacterInfoStatObjectBasicStatObject | None = None  # 스탯 정보
    symbol_stat_object: BattlePracticeCharacterInfoStatObjectSymbolStatObject | None = None  # 장착 심볼 정보
    other_stat_object: BattlePracticeCharacterInfoStatObjectOtherStatObject | None = None  # 기타 능력치 영향 요소


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectBasicStatObject(ApiModel):
    """스탯 정보"""
    final_stat: list[BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat] = field(default_factory=list)  # 현재 스탯 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat(ApiModel):
    """BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat"""
    stat_name: str | None = None  # 스탯 명
    stat_value: str | None = None  # 스탯 값


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectSymbolStatObject(ApiModel):
    """장착 심볼 정보"""
    symbol: list[BattlePracticeCharacterInfoStatObjectSymbolStatObjectSymbol] = field(default_factory=list)  # 심볼 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectSymbolStatObjectSymbol(ApiModel):
    """BattlePracticeCharacterInfoStatObjectSymbolStatObjectSymbol"""
    symbol_name: str | None = None  # 심볼 명
    symbol_icon: str | None = None  # 심볼 아이콘
    symbol_description: str | None = None  # 심볼 설명
    symbol_other_effect_description: str | None = None  # 심볼 부가 효과 설명
    symbol_force: str | None = None  # 심볼로 인한 증가 수치
    symbol_level: int | None = None  # 심볼 레벨
    symbol_str: str | None = None  # 심볼로 증가한 힘
    symbol_dex: str | None = None  # 심볼로 증가한 민첩
    symbol_int: str | None = None  # 심볼로 증가한 지력
    symbol_luk: str | None = None  # 심볼로 증가한 운
    symbol_hp: str | None = None  # 심볼로 증가한 체력
    symbol_drop_rate: str | None = None  # 심볼로 증가한 아이템 드롭률
    symbol_meso_rate: str | None = None  # 심볼로 증가한 메소 획득량
    symbol_exp_rate: str | None = None  # 심볼로 증가한 경험치 획득량
    symbol_growth_count: int | None = None  # 현재 보유 성장치
    symbol_require_growth_count: int | None = None  # 성장 시 필요한 성장치


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectOtherStatObject(ApiModel):
    """기타 능력치 영향 요소"""
    other_stat: list[BattlePracticeCharacterInfoStatObjectOtherStatObjectOtherStat] = field(default_factory=list)  # 능력치에 영향을 주는 요소 및 스탯 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoStatObjectOtherStatObjectOtherStat(ApiModel):
    """BattlePracticeCharacterInfoStatObjectOtherStatObjectOtherStat"""
    other_stat_type: str | None = None  # 스탯 타입
    stat_info: list[BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat] = field(default_factory=list)  # 스탯 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHyperStatObject(ApiModel):
    """하이퍼 스탯 정보"""
    hyper_stat: list[BattlePracticeCharacterInfoHyperStatObjectHyperStat] = field(default_factory=list)  # 하이퍼 스탯 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHyperStatObjectHyperStat(ApiModel):
    """BattlePracticeCharacterInfoHyperStatObjectHyperStat"""
    stat_type: str | None = None  # 스탯 종류
    stat_level: int | None = None  # 스탯 레벨
    stat_increase: str | None = None  # 스탯 상승량


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPropensityObject(ApiModel):
    """성향 정보"""
    charisma_level: int | None = None  # 카리스마 레벨
    sensibility_level: int | None = None  # 감성 레벨
    insight_level: int | None = None  # 통찰력 레벨
    willingness_level: int | None = None  # 의지 레벨
    handicraft_level: int | None = None  # 손재주 레벨
    charm_level: int | None = None  # 매력 레벨


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoAbilityObject(ApiModel):
    """어빌리티 정보"""
    ability_info: list[BattlePracticeCharacterInfoAbilityObjectAbilityInfo] = field(default_factory=list)  # 어빌리티 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoAbilityObjectAbilityInfo(ApiModel):
    """BattlePracticeCharacterInfoAbilityObjectAbilityInfo"""
    ability_no: str | None = None  # 어빌리티 번호
    ability_grade: str | None = None  # 어빌리티 등급
    ability_value: str | None = None  # 어빌리티 옵션 및 수치


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObject(ApiModel):
    """장착 장비(캐시 장비 제외) 정보"""
    item_equipment_object: BattlePracticeCharacterInfoItemObjectItemEquipmentObject | None = None  # 장착 장비 정보
    set_effect_object: BattlePracticeCharacterInfoItemObjectSetEffectObject | None = None  # 적용 세트 효과 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObject(ApiModel):
    """장착 장비 정보"""
    item_equipment: list[BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipment] = field(default_factory=list)  # 장비 정보
    title: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectTitle | None = None  # 칭호 정보
    dragon_equipment: list[BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment] = field(default_factory=list)  # 에반 드래곤 장비 정보 (에반인 경우 응답)
    mechanic_equipment: list[BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment] = field(default_factory=list)  # 메카닉 장비 정보 (메카닉인 경우 응답)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipment(ApiModel):
    """BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipment"""
    item_equipment_part: str | None = None  # 장비 부위 명
    item_equipment_slot: str | None = None  # 장비 슬롯 위치
    item_name: str | None = None  # 장비 명
    item_icon: str | None = None  # 장비 아이콘
    item_description: str | None = None  # 장비 설명
    item_shape_name: str | None = None  # 장비 외형
    item_shape_icon: str | None = None  # 장비 외형 아이콘
    item_gender: str | None = None  # 전용 성별
    item_total_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption | None = None  # 장비 최종 옵션 정보
    item_base_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption | None = None  # 장비 기본 옵션 정보
    potential_option_flag: str | None = None  # 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
    additional_potential_option_flag: str | None = None  # 에디셔널 잠재능력 개방 여부 (true 봉인, false 봉인 없음)
    potential_option_grade: str | None = None  # 잠재능력 등급
    additional_potential_option_grade: str | None = None  # 에디셔널 잠재능력 등급
    soul_potential_grade: str | None = None  # 소울 잠재능력 등급
    soul_potential_amplified_grade: int | None = None  # 소울 증폭 단계
    potential_option_1: str | None = None  # 잠재능력 첫 번째 옵션
    potential_option_2: str | None = None  # 잠재능력 두 번째 옵션
    potential_option_3: str | None = None  # 잠재능력 세 번째 옵션
    additional_potential_option_1: str | None = None  # 에디셔널 잠재능력 첫 번째 옵션
    additional_potential_option_2: str | None = None  # 에디셔널 잠재능력 두 번째 옵션
    additional_potential_option_3: str | None = None  # 에디셔널 잠재능력 세 번째 옵션
    soul_potential_option_1: str | None = None  # 소울 잠재능력 첫 번째 옵션
    soul_potential_option_2: str | None = None  # 소울 잠재능력 두 번째 옵션
    soul_potential_option_3: str | None = None  # 소울 잠재능력 세 번째 옵션
    equipment_level_increase: int | None = None  # 착용 레벨 증가
    item_exceptional_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemExceptionalOption | None = None  # 장비 특별 옵션 정보
    item_add_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption | None = None  # 장비 추가 옵션
    growth_exp: int | None = None  # 성장 경험치
    growth_level: int | None = None  # 성장 레벨
    scroll_upgrade: str | None = None  # 주문서 횟수
    cuttable_count: str | None = None  # 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
    golden_hammer_flag: str | None = None  # 황금 망치 재련 적용 (1:적용, 이외 미 적용)
    scroll_resilience_count: str | None = None  # 복구 가능 횟수
    scroll_upgrade_able_count: str | None = None  # 주문서 잔여 횟수
    soul_name: str | None = None  # 소울 명
    soul_option: str | None = None  # 소울 옵션
    soul_pad: str | None = None  # 소울 공격력 증가 옵션
    soul_mad: str | None = None  # 소울 마력 증가 옵션
    soul_active: str | None = None  # 소울 활성 여부 (0:비활성, 1:활성)
    item_etc_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption | None = None  # 장비 기타 옵션 정보
    starforce: str | None = None  # 강화 단계
    starforce_scroll_flag: str | None = None  # 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
    item_starforce_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption | None = None  # 장비 스타포스 옵션 정보
    special_ring_level: int | None = None  # 특수 반지 레벨
    date_expire: str | None = None  # 장비 유효 기간(KST)
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption(ApiModel):
    """장비 최종 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력
    armor: str | None = None  # 방어력
    speed: str | None = None  # 이동속도
    jump: str | None = None  # 점프력
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가 (%)
    ignore_monster_armor: str | None = None  # 몬스터 방어율 무시(%)
    all_stat: str | None = None  # 올스탯(%)
    damage: str | None = None  # 데미지(%)
    equipment_level_decrease: int | None = None  # 착용 레벨 감소
    max_hp_rate: str | None = None  # 최대 HP(%)
    max_mp_rate: str | None = None  # 최대 MP(%)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption(ApiModel):
    """장비 기본 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력
    armor: str | None = None  # 방어력
    speed: str | None = None  # 이동속도
    jump: str | None = None  # 점프력
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가 (%)
    ignore_monster_armor: str | None = None  # 몬스터 방어율 무시(%)
    all_stat: str | None = None  # 올스탯(%)
    max_hp_rate: str | None = None  # 최대 HP(%)
    max_mp_rate: str | None = None  # 최대 MP(%)
    base_equipment_level: int | None = None  # 기본 착용 레벨


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemExceptionalOption(ApiModel):
    """장비 특별 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력
    exceptional_upgrade: int | None = None  # 익셉셔널 강화 적용 횟수


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption(ApiModel):
    """장비 추가 옵션"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력
    armor: str | None = None  # 방어력
    speed: str | None = None  # 이동속도
    jump: str | None = None  # 점프력
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가 (%)
    damage: str | None = None  # 데미지(%)
    all_stat: str | None = None  # 올스탯(%)
    equipment_level_decrease: int | None = None  # 착용 레벨 감소


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption(ApiModel):
    """장비 기타 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력
    armor: str | None = None  # 방어력
    speed: str | None = None  # 이동속도
    jump: str | None = None  # 점프력


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectTitle(ApiModel):
    """칭호 정보"""
    title_name: str | None = None  # 칭호 장비 명
    title_icon: str | None = None  # 칭호 아이콘
    title_description: str | None = None  # 칭호 설명
    date_expire: str | None = None  # 칭호 유효 기간 (KST)
    date_option_expire: str | None = None  # 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST)
    title_shape_name: str | None = None  # 외형 설정에 등록한 칭호 장비 명
    title_shape_icon: str | None = None  # 외형 설정에 등록한 칭호 아이콘
    title_shape_description: str | None = None  # 외형 설정에 등록한 칭호 설명


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment(ApiModel):
    """BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment"""
    item_equipment_part: str | None = None  # 장비 부위 명
    item_equipment_slot: str | None = None  # 장비 슬롯 위치
    item_name: str | None = None  # 장비 명
    item_icon: str | None = None  # 장비 아이콘
    item_description: str | None = None  # 장비 설명
    item_shape_name: str | None = None  # 장비 외형
    item_shape_icon: str | None = None  # 장비 외형 아이콘
    item_gender: str | None = None  # 전용 성별
    item_total_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption | None = None  # 장비 최종 옵션 정보
    item_base_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption | None = None  # 아이템 기본 옵션 정보
    equipment_level_increase: int | None = None  # 착용 레벨 증가
    item_exceptional_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipmentItemExceptionalOption | None = None  # 아이템 특별 옵션 정보
    item_add_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption | None = None  # 아이템 추가 옵션
    growth_exp: int | None = None  # 성장 경험치
    growth_level: int | None = None  # 성장 레벨
    scroll_upgrade: str | None = None  # 주문서 횟수
    cuttable_count: str | None = None  # 가위 사용 가능 횟수
    golden_hammer_flag: str | None = None  # 황금 망치 재련 적용
    scroll_resilience_count: str | None = None  # 복구 가능 횟수
    scroll_upgrade_able_count: str | None = None  # 주문서 잔여 횟수
    soul_name: str | None = None  # 소울 명
    soul_option: str | None = None  # 소울 옵션
    item_etc_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption | None = None  # 아이템 기타 옵션 정보
    starforce: str | None = None  # 강화 단계
    starforce_scroll_flag: str | None = None  # 장비 강화 주문서 사용 여부
    item_starforce_option: BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption | None = None  # 장비 스타포스 옵션 정보
    special_ring_level: int | None = None  # 특수 반지 레벨
    date_expire: str | None = None  # 장비 유효 기간
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipmentItemExceptionalOption(ApiModel):
    """아이템 특별 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectSetEffectObject(ApiModel):
    """적용 세트 효과 정보"""
    set_effect: list[BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffect] = field(default_factory=list)  # 세트 효과 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffect(ApiModel):
    """BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffect"""
    set_name: str | None = None  # 세트 효과 명
    total_set_count: int | None = None  # 세트 개수 (럭키 아이템 포함)
    set_effect_info: list[BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffectSetEffectInfo] = field(default_factory=list)  # 적용 중인 세트 효과 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffectSetEffectInfo(ApiModel):
    """BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffectSetEffectInfo"""
    set_count: int | None = None  # 세트 효과 레벨 (장비 수)
    set_option: str | None = None  # 세트 효과


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoCashItemObject(ApiModel):
    """장착 캐시 장비 정보"""
    cash_item_equipment_base: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase] = field(default_factory=list)  # 장착 중인 캐시 장비
    additional_cash_item_equipment_base: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase] = field(default_factory=list)  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에서 장착 중인 캐시 장비
    world_share_master_label_activate_flag: str | None = None  # 월드 공유 마스터라벨 슬롯 활성화 여부 (0:미활성, 1:활성)
    world_share_master_label_base: list[BattlePracticeCharacterInfoCashItemObjectWorldShareMasterLabelBase] = field(default_factory=list)  # 월드 공유 마스터라벨 장착 장비


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase(ApiModel):
    """BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase"""
    cash_item_equipment_part: str | None = None  # 캐시 장비 부위 명
    cash_item_equipment_slot: str | None = None  # 캐시 장비 슬롯 위치
    cash_item_name: str | None = None  # 캐시 장비 명
    cash_item_icon: str | None = None  # 캐시 장비 아이콘
    cash_item_description: str | None = None  # 캐시 장비 설명
    cash_item_option: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 캐시 장비의 옵션
    date_expire: str | None = None  # 캐시 장비 유효 기간 (KST)
    date_option_expire: str | None = None  # 캐시 장비 옵션 유효 기간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption(ApiModel):
    """BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption"""
    option_type: str | None = None  # 옵션 타입
    option_value: str | None = None  # 옵션 값


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoCashItemObjectWorldShareMasterLabelBase(ApiModel):
    """BattlePracticeCharacterInfoCashItemObjectWorldShareMasterLabelBase"""
    cash_item_equipment_part: str | None = None  # 캐시 장비 부위 명
    cash_item_equipment_slot: str | None = None  # 캐시 장비 슬롯 위치
    cash_item_name: str | None = None  # 캐시 장비 명
    cash_item_icon: str | None = None  # 캐시 장비 아이콘
    cash_item_description: str | None = None  # 캐시 장비 설명
    cash_item_option: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 캐시 장비 옵션
    date_expire: str | None = None  # 캐시 장비 유효 기간 (KST)
    date_option_expire: str | None = None  # 캐시 장비 옵션 유효 기간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    cash_item_label: str | None = None  # 캐시 장비 라벨 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPetObject(ApiModel):
    """장착 펫 정보"""
    pet_activate_flag: str | None = None  # 활성화된 펫 유형 (0:캐릭터 펫, 1:월드 공유 펫)
    pet_1_name: str | None = None  # 펫1 명
    pet_1_nickname: str | None = None  # 펫1 닉네임
    pet_1_icon: str | None = None  # 펫1 아이콘
    pet_1_description: str | None = None  # 펫1 설명
    pet_1_equipment: BattlePracticeCharacterInfoPetObjectPet1Equipment | None = None  # 펫1 장착 정보
    pet_1_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 펫1 버프 자동스킬 정보
    pet_1_pet_type: str | None = None  # 펫1 원더 펫 종류
    pet_1_skill: list[str] = field(default_factory=list)  # 펫1 펫 보유 스킬
    pet_1_date_expire: str | None = None  # 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    pet_2_name: str | None = None  # 펫2 명
    pet_2_nickname: str | None = None  # 펫2 닉네임
    pet_2_icon: str | None = None  # 펫2 아이콘
    pet_2_description: str | None = None  # 펫2 설명
    pet_2_equipment: BattlePracticeCharacterInfoPetObjectPet1Equipment | None = None  # 펫2 장착 정보
    pet_2_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 펫2 버프 자동스킬 정보
    pet_2_pet_type: str | None = None  # 펫2 원더 펫 종류
    pet_2_skill: list[str] = field(default_factory=list)  # 펫2 펫 보유 스킬
    pet_2_date_expire: str | None = None  # 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    pet_3_name: str | None = None  # 펫3 명
    pet_3_nickname: str | None = None  # 펫3 닉네임
    pet_3_icon: str | None = None  # 펫3 아이콘
    pet_3_description: str | None = None  # 펫3 설명
    pet_3_equipment: BattlePracticeCharacterInfoPetObjectPet1Equipment | None = None  # 펫3 장착 정보
    pet_3_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 펫3 버프 자동스킬 정보
    pet_3_pet_type: str | None = None  # 펫3 원더 펫 종류
    pet_3_skill: list[str] = field(default_factory=list)  # 펫3 펫 보유 스킬
    pet_3_date_expire: str | None = None  # 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_1_name: str | None = None  # 월드 공유 펫1 명
    world_share_pet_1_nickname: str | None = None  # 월드 공유 펫1 닉네임
    world_share_pet_1_icon: str | None = None  # 월드 공유 펫1 아이콘
    world_share_pet_1_description: str | None = None  # 월드 공유 펫1 설명
    world_share_pet_1_pet_type: str | None = None  # 월드 공유 펫1 원더 펫 종류
    world_share_pet_1_equipment: BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment | None = None  # 월드 공유 펫1 장착 정보
    world_share_pet_1_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 월드 공유 펫1 버프 자동스킬 정보
    world_share_pet_1_skill: list[str] = field(default_factory=list)  # 월드 공유 펫1 펫 보유 스킬
    world_share_pet_1_date_expire: str | None = None  # 월드 공유 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_2_name: str | None = None  # 월드 공유 펫2 명
    world_share_pet_2_nickname: str | None = None  # 월드 공유 펫2 닉네임
    world_share_pet_2_icon: str | None = None  # 월드 공유 펫2 아이콘
    world_share_pet_2_description: str | None = None  # 월드 공유 펫2 설명
    world_share_pet_2_pet_type: str | None = None  # 월드 공유 펫2 원더 펫 종류
    world_share_pet_2_equipment: BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment | None = None  # 월드 공유 펫2 장착 정보
    world_share_pet_2_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 월드 공유 펫2 버프 자동스킬 정보
    world_share_pet_2_skill: list[str] = field(default_factory=list)  # 월드 공유 펫2 펫 보유 스킬
    world_share_pet_2_date_expire: str | None = None  # 월드 공유 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_3_name: str | None = None  # 월드 공유 펫3 명
    world_share_pet_3_nickname: str | None = None  # 월드 공유 펫3 닉네임
    world_share_pet_3_icon: str | None = None  # 월드 공유 펫3 아이콘
    world_share_pet_3_description: str | None = None  # 월드 공유 펫3 설명
    world_share_pet_3_pet_type: str | None = None  # 월드 공유 펫3 원더 펫 종류
    world_share_pet_3_equipment: BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment | None = None  # 월드 공유 펫3 장착 정보
    world_share_pet_3_auto_skill: BattlePracticeCharacterInfoPetObjectPet1AutoSkill | None = None  # 월드 공유 펫3 버프 자동스킬 정보
    world_share_pet_3_skill: list[str] = field(default_factory=list)  # 월드 공유 펫3 펫 보유 스킬
    world_share_pet_3_date_expire: str | None = None  # 월드 공유 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    petite_luna_pet_skill: list[BattlePracticeCharacterInfoPetObjectPetiteLunaPetSkill] = field(default_factory=list)  # 루나 쁘띠 펫 스킬 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPetObjectPet1Equipment(ApiModel):
    """펫1 장착 정보"""
    item_name: str | None = None  # 아이템 명
    item_icon: str | None = None  # 아이템 아이콘
    item_description: str | None = None  # 아이템 설명
    item_option: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 아이템의 표기상 옵션
    scroll_upgrade: int | None = None  # 주문서 횟수
    scroll_upgradable: int | None = None  # 주문서 잔여 횟수
    item_shape: str | None = None  # 아이템 외형
    item_shape_icon: str | None = None  # 아이템 외형 아이콘
    item_date_expire: str | None = None  # 아이템 만료시간


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPetObjectPet1AutoSkill(ApiModel):
    """펫1 버프 자동스킬 정보"""
    skill_1: str | None = None  # 첫 번째 슬롯에 등록된 자동 스킬 명
    skill_1_icon: str | None = None  # 첫 번째 슬롯에 등록된 자동 스킬의아이콘
    skill_2: str | None = None  # 두 번째 슬롯에 등록된 자동 스킬 명
    skill_2_icon: str | None = None  # 두 번째 슬롯에 등록된 자동 스킬 아이콘


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment(ApiModel):
    """월드 공유 펫1 장착 정보"""
    item_name: str | None = None  # 아이템 명
    item_icon: str | None = None  # 아이템 아이콘
    item_description: str | None = None  # 아이템 설명
    item_option: list[BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 아이템의 표기상 옵션
    scroll_upgrade: int | None = None  # 주문서 횟수
    scroll_upgradable: int | None = None  # 주문서 잔여 횟수
    item_shape: str | None = None  # 아이템 외형
    item_shape_icon: str | None = None  # 아이템 외형 아이콘
    item_date_expire: str | None = None  # 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoPetObjectPetiteLunaPetSkill(ApiModel):
    """BattlePracticeCharacterInfoPetObjectPetiteLunaPetSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_effect: str | None = None  # 스킬 효과 설명
    skill_icon: str | None = None  # 스킬 아이콘


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoSkillObject(ApiModel):
    """스킬 정보"""
    character_skill: list[BattlePracticeCharacterInfoSkillObjectCharacterSkill] = field(default_factory=list)  # 스킬 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoSkillObjectCharacterSkill(ApiModel):
    """BattlePracticeCharacterInfoSkillObjectCharacterSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: int | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 레벨 별 효과 설명
    skill_icon: str | None = None  # 스킬 아이콘


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoLinkSkillObject(ApiModel):
    """링크 스킬 정보"""
    character_link_skill: list[BattlePracticeCharacterInfoSkillObjectCharacterSkill] = field(default_factory=list)  # 링크 스킬 정보
    character_owned_link_skill: BattlePracticeCharacterInfoSkillObjectCharacterSkill | None = None  # 내 링크 스킬 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoVMatrixObject(ApiModel):
    """V 매트릭스 정보"""
    character_v_core_equipment: list[BattlePracticeCharacterInfoVMatrixObjectCharacterVCoreEquipment] = field(default_factory=list)  # V코어 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoVMatrixObjectCharacterVCoreEquipment(ApiModel):
    """BattlePracticeCharacterInfoVMatrixObjectCharacterVCoreEquipment"""
    slot_id: str | None = None  # 슬롯 인덱스
    slot_level: int | None = None  # 슬롯 레벨
    v_core_name: str | None = None  # 코어 명
    v_core_type: str | None = None  # 코어 타입
    v_core_level: int | None = None  # 코어의 레벨
    v_core_skill_1: str | None = None  # 코어에 해당하는 스킬 명
    v_core_skill_2: str | None = None  # (강화 코어인 경우) 코어에 해당하는 두 번째 스킬 명
    v_core_skill_3: str | None = None  # (강화 코어인 경우) 코어에 해당하는 세 번째 스킬 명


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObject(ApiModel):
    """HEXA 매트릭스 정보"""
    hexa_core_object: BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObject | None = None  # HEXA 매트릭스 코어 정보
    hexa_matrix_stat_object: BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObject | None = None  # HEXA 매트릭스 스탯 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObject(ApiModel):
    """HEXA 매트릭스 코어 정보"""
    character_hexa_core_equipment: list[BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipment] = field(default_factory=list)  # HEXA 코어 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipment(ApiModel):
    """BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipment"""
    hexa_core_name: str | None = None  # 코어 명
    hexa_core_level: int | None = None  # 코어 레벨
    hexa_core_type: str | None = None  # 코어 타입
    linked_skill: list[BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipmentLinkedSkill] = field(default_factory=list)  # 연결된 스킬


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipmentLinkedSkill(ApiModel):
    """BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipmentLinkedSkill"""
    hexa_skill_id: str | None = None  # HEXA 스킬 명


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObject(ApiModel):
    """HEXA 매트릭스 스탯 정보"""
    character_hexa_stat_core: list[BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 I 코어 정보
    character_hexa_stat_core_2: list[BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 II 코어 정보
    character_hexa_stat_core_3: list[BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 III 코어 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore(ApiModel):
    """BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore"""
    slot_id: str | None = None  # 슬롯 인덱스
    main_stat_name: str | None = None  # 메인 스탯 명
    sub_stat_name_1: str | None = None  # 첫 번째 서브 명
    sub_stat_name_2: str | None = None  # 두 번째 서브 명
    main_stat_level: float | None = None  # 메인 스탯 레벨
    sub_stat_level_1: float | None = None  # 첫 번째 서브 레벨
    sub_stat_level_2: float | None = None  # 두 번째 서브 레벨
    stat_grade: float | None = None  # 스텟 코어 등급


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoRingReserveSkillObject(ApiModel):
    """예비 특수 반지 슬롯에 장착한 특수 반지 정보"""
    special_ring_reserve_name: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지
    special_ring_reserve_level: int | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 레벨
    special_ring_reserve_icon: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 아이콘
    special_ring_reserve_description: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 설명


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoUnionRaiderObject(ApiModel):
    """유니온 공격대 정보"""
    union_raider_stat: list[str] = field(default_factory=list)  # 유니온 공격대원 효과
    union_occupied_stat: list[str] = field(default_factory=list)  # 유니온 공격대 점령 효과
    union_state_stat: list[str] = field(default_factory=list)  # 적용 중인 유니온 스탯 효과


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoUnionArtifactObject(ApiModel):
    """유니온 아티팩트 정보"""
    union_artifact_effect: list[BattlePracticeCharacterInfoUnionArtifactObjectUnionArtifactEffect] = field(default_factory=list)  # 아티팩트 효과 정보


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoUnionArtifactObjectUnionArtifactEffect(ApiModel):
    """BattlePracticeCharacterInfoUnionArtifactObjectUnionArtifactEffect"""
    name: str | None = None  # 아티팩트 효과 명
    level: float | None = None  # 아티팩트 효과 레벨


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoUnionChampionObject(ApiModel):
    """유니온 챔피언 정보"""
    champion_badge_total_info: list[BattlePracticeCharacterInfoUnionChampionObjectChampionBadgeTotalInfo] = field(default_factory=list)  # 유니온 챔피언 휘장


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoUnionChampionObjectChampionBadgeTotalInfo(ApiModel):
    """BattlePracticeCharacterInfoUnionChampionObjectChampionBadgeTotalInfo"""
    stat: str | None = None  # 유니온 챔피언 휘장 효과


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoGuildObject(ApiModel):
    """길드 정보"""
    guild_skill: list[BattlePracticeCharacterInfoGuildObjectGuildSkill] = field(default_factory=list)  # 길드 스킬 목록
    guild_noblesse_skill: list[BattlePracticeCharacterInfoGuildObjectGuildSkill] = field(default_factory=list)  # 노블레스 스킬 목록


@dataclass(kw_only=True)
class BattlePracticeCharacterInfoGuildObjectGuildSkill(ApiModel):
    """BattlePracticeCharacterInfoGuildObjectGuildSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: float | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 레벨별 효과
    skill_icon: str | None = None  # 스킬 아이콘
