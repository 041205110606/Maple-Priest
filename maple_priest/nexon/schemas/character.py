"""메이플스토리 캐릭터 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/character.yaml
문서: docs/nexon-openapi/maplestory/character.md

엔드포인트 응답 모델: Achievement, Character, CharacterAbility, CharacterAndroidEquipment, CharacterBasic, CharacterBeautyEquipment, CharacterCashItemEquipment, CharacterDojang, CharacterHexaMatrix, CharacterHexaMatrixStat, CharacterHyperStat, CharacterItemEquipment, CharacterLinkSkill, CharacterList, CharacterOtherStat, CharacterPetEquipment, CharacterPopularity, CharacterPropensity, CharacterSetEffect, CharacterSkill, CharacterStat, CharacterSymbolEquipment, CharacterVMatrix, RingExchangeSkillEquipment, RingReserveSkillEquipment
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['CharacterList', 'CharacterListAccountList', 'CharacterListAccountListCharacterList', 'Achievement', 'AchievementAccountList', 'AchievementAccountListAchievementAchieve', 'Character', 'CharacterBasic', 'CharacterPopularity', 'CharacterStat', 'CharacterStatFinalStat', 'CharacterHyperStat', 'CharacterHyperStatHyperStatPreset1', 'CharacterPropensity', 'CharacterAbility', 'CharacterAbilityAbilityInfo', 'CharacterAbilityAbilityPreset1', 'CharacterItemEquipment', 'CharacterItemEquipmentItemEquipment', 'CharacterItemEquipmentItemEquipmentItemTotalOption', 'CharacterItemEquipmentItemEquipmentItemBaseOption', 'CharacterItemEquipmentItemEquipmentItemExceptionalOption', 'CharacterItemEquipmentItemEquipmentItemAddOption', 'CharacterItemEquipmentItemEquipmentItemEtcOption', 'CharacterItemEquipmentItemEquipmentPreset1', 'CharacterItemEquipmentTitle', 'CharacterItemEquipmentTitleTitlePreset1', 'CharacterItemEquipmentMedalShape', 'CharacterItemEquipmentDragonEquipment', 'CharacterItemEquipmentDragonEquipmentItemExceptionalOption', 'CharacterCashItemEquipment', 'CharacterCashItemEquipmentCashItemEquipmentBase', 'CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption', 'CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism', 'CharacterCashItemEquipmentCashItemEquipmentBaseCustomOrigin', 'CharacterCashItemEquipmentWorldShareMasterLabelBase', 'CharacterSymbolEquipment', 'CharacterSymbolEquipmentSymbol', 'CharacterSetEffect', 'CharacterSetEffectSetEffect', 'CharacterSetEffectSetEffectSetEffectInfo', 'CharacterBeautyEquipment', 'CharacterBeautyEquipmentCharacterHair', 'CharacterBeautyEquipmentCharacterFace', 'CharacterBeautyEquipmentCharacterSkin', 'CharacterAndroidEquipment', 'CharacterAndroidEquipmentAndroidCashItemEquipment', 'CharacterAndroidEquipmentAndroidCashItemEquipmentCashItemColoringPrism', 'CharacterAndroidEquipmentAndroidPreset1', 'CharacterPetEquipment', 'CharacterPetEquipmentPet1Equipment', 'CharacterPetEquipmentPet1AutoSkill', 'CharacterPetEquipmentWorldSharePetEquipmentPreset', 'CharacterPetEquipmentPetiteLunaPetSkill', 'CharacterSkill', 'CharacterSkillCharacterSkill', 'CharacterLinkSkill', 'CharacterLinkSkillCharacterLinkSkill', 'CharacterLinkSkillCharacterLinkSkillPreset1', 'CharacterVMatrix', 'CharacterVMatrixCharacterVCoreEquipment', 'CharacterVMatrixCharacterVCoreEquipmentPreset1', 'CharacterHexaMatrix', 'CharacterHexaMatrixCharacterHexaCoreEquipment', 'CharacterHexaMatrixCharacterHexaCoreEquipmentLinkedSkill', 'CharacterHexaMatrixStat', 'CharacterHexaMatrixStatCharacterHexaStatCore', 'CharacterDojang', 'CharacterOtherStat', 'CharacterOtherStatOtherStat', 'RingExchangeSkillEquipment', 'RingReserveSkillEquipment']


@dataclass(kw_only=True)
class CharacterList(ApiModel):
    """캐릭터 목록 조회 응답 (/maplestory/v1/character/list)"""
    account_list: list[CharacterListAccountList] = field(default_factory=list)  # 메이플스토리 계정 목록


@dataclass(kw_only=True)
class CharacterListAccountList(ApiModel):
    """CharacterListAccountList"""
    account_id: str | None = None  # 메이플스토리 계정 식별자
    character_list: list[CharacterListAccountListCharacterList] = field(default_factory=list)  # 캐릭터 목록


@dataclass(kw_only=True)
class CharacterListAccountListCharacterList(ApiModel):
    """CharacterListAccountListCharacterList"""
    ocid: str | None = None  # 캐릭터 식별자
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    character_class: str | None = None  # 캐릭터 직업
    character_level: int | None = None  # 캐릭터 레벨


@dataclass(kw_only=True)
class Achievement(ApiModel):
    """업적 정보 조회 응답 (/maplestory/v1/user/achievement)"""
    account_list: list[AchievementAccountList] = field(default_factory=list)  # 메이플스토리 계정 목록


@dataclass(kw_only=True)
class AchievementAccountList(ApiModel):
    """AchievementAccountList"""
    account_id: str | None = None  # 메이플스토리 계정 식별자
    achievement_achieve: list[AchievementAccountListAchievementAchieve] = field(default_factory=list)  # 달성 업적 정보


@dataclass(kw_only=True)
class AchievementAccountListAchievementAchieve(ApiModel):
    """AchievementAccountListAchievementAchieve"""
    achievement_name: str | None = None  # 업적 명
    achievement_description: str | None = None  # 업적 설명


@dataclass(kw_only=True)
class Character(ApiModel):
    """캐릭터 식별자(ocid) 조회 응답 (/maplestory/v1/id)"""
    ocid: str | None = None  # 캐릭터 식별자


@dataclass(kw_only=True)
class CharacterBasic(ApiModel):
    """기본 정보 조회 응답 (/maplestory/v1/character/basic)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    character_gender: str | None = None  # 캐릭터 성별
    character_class: str | None = None  # 캐릭터 직업
    character_class_level: str | None = None  # 캐릭터 전직 차수
    character_level: int | None = None  # 캐릭터 레벨
    character_exp: int | None = None  # 현재 레벨에서 보유한 경험치
    character_exp_rate: str | None = None  # 현재 레벨에서 경험치 퍼센트
    character_guild_name: str | None = None  # 캐릭터 소속 길드 명
    character_image: str | None = None  # 캐릭터 외형 이미지
    character_date_create: str | None = None  # 캐릭터 생성일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    access_flag: str | None = None  # 최근 7일간 접속 여부 (true 접속, false 미접속)
    liberation_quest_clear: str | None = None  # 해방 퀘스트 완료 여부 (0:미완료, 1:제네시스 무기 해방, 2:데스티니 무기 1차 해방, 3:데스티니 무기 2차 초월)


@dataclass(kw_only=True)
class CharacterPopularity(ApiModel):
    """인기도 정보 조회 응답 (/maplestory/v1/character/popularity)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    popularity: int | None = None  # 캐릭터 인기도


@dataclass(kw_only=True)
class CharacterStat(ApiModel):
    """종합 능력치 정보 조회 응답 (/maplestory/v1/character/stat)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    final_stat: list[CharacterStatFinalStat] = field(default_factory=list)  # 현재 스탯 정보
    remain_ap: int | None = None  # 잔여 AP


@dataclass(kw_only=True)
class CharacterStatFinalStat(ApiModel):
    """CharacterStatFinalStat"""
    stat_name: str | None = None  # 스탯 명
    stat_value: str | None = None  # 스탯 값


@dataclass(kw_only=True)
class CharacterHyperStat(ApiModel):
    """하이퍼스탯 정보 조회 응답 (/maplestory/v1/character/hyper-stat)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    use_preset_no: str | None = None  # 적용 중인 프리셋 번호
    use_available_hyper_stat: int | None = None  # 사용 가능한 최대 하이퍼스탯 포인트
    hyper_stat_preset_1: list[CharacterHyperStatHyperStatPreset1] = field(default_factory=list)  # 1번 프리셋 하이퍼 스탯 정보
    hyper_stat_preset_1_remain_point: int | None = None  # 1번 프리셋 하이퍼 스탯 잔여 포인트
    hyper_stat_preset_2: list[CharacterHyperStatHyperStatPreset1] = field(default_factory=list)  # 2번 프리셋 하이퍼 스탯 정보
    hyper_stat_preset_2_remain_point: int | None = None  # 2번 프리셋 하이퍼 스탯 잔여 포인트
    hyper_stat_preset_3: list[CharacterHyperStatHyperStatPreset1] = field(default_factory=list)  # 3번 프리셋 하이퍼 스탯 정보
    hyper_stat_preset_3_remain_point: int | None = None  # 3번 프리셋 하이퍼 스탯 잔여 포인트


@dataclass(kw_only=True)
class CharacterHyperStatHyperStatPreset1(ApiModel):
    """CharacterHyperStatHyperStatPreset1"""
    stat_type: str | None = None  # 스탯 종류
    stat_point: int | None = None  # 스탯 투자 포인트
    stat_level: int | None = None  # 스탯 레벨
    stat_increase: str | None = None  # 스탯 상승량


@dataclass(kw_only=True)
class CharacterPropensity(ApiModel):
    """성향 정보 조회 응답 (/maplestory/v1/character/propensity)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    charisma_level: int | None = None  # 카리스마 레벨
    sensibility_level: int | None = None  # 감성 레벨
    insight_level: int | None = None  # 통찰력 레벨
    willingness_level: int | None = None  # 의지 레벨
    handicraft_level: int | None = None  # 손재주 레벨
    charm_level: int | None = None  # 매력 레벨


@dataclass(kw_only=True)
class CharacterAbility(ApiModel):
    """어빌리티 정보 조회 응답 (/maplestory/v1/character/ability)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    ability_grade: str | None = None  # 어빌리티 등급
    ability_info: list[CharacterAbilityAbilityInfo] = field(default_factory=list)  # 어빌리티 정보
    remain_fame: int | None = None  # 보유 명성치
    preset_no: int | None = None  # 적용 중인 어빌리티 프리셋 번호(number)
    ability_preset_1: CharacterAbilityAbilityPreset1 | None = None  # 어빌리티 1번 프리셋 전체 정보
    ability_preset_2: CharacterAbilityAbilityPreset1 | None = None  # 어빌리티 2번 프리셋 전체 정보
    ability_preset_3: CharacterAbilityAbilityPreset1 | None = None  # 어빌리티 3번 프리셋 전체 정보


@dataclass(kw_only=True)
class CharacterAbilityAbilityInfo(ApiModel):
    """CharacterAbilityAbilityInfo"""
    ability_no: str | None = None  # 어빌리티 번호
    ability_grade: str | None = None  # 어빌리티 등급
    ability_value: str | None = None  # 어빌리티 옵션 및 수치


@dataclass(kw_only=True)
class CharacterAbilityAbilityPreset1(ApiModel):
    """어빌리티 1번 프리셋 전체 정보"""
    ability_preset_grade: str | None = None  # 어빌리티 1번 프리셋의 어빌리티 등급
    ability_info: list[CharacterAbilityAbilityInfo] = field(default_factory=list)  # 어빌리티 1번 프리셋 정보


@dataclass(kw_only=True)
class CharacterItemEquipment(ApiModel):
    """장착 장비 정보 조회 (캐시 장비 제외) 응답 (/maplestory/v1/character/item-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_gender: str | None = None  # 캐릭터 성별
    character_class: str | None = None  # 캐릭터 직업
    preset_no: int | None = None  # 적용 중인 장비 프리셋 번호(number)
    item_equipment: list[CharacterItemEquipmentItemEquipment] = field(default_factory=list)  # 장비 정보
    item_equipment_preset_1: list[CharacterItemEquipmentItemEquipmentPreset1] = field(default_factory=list)  # 1번 프리셋 장비 정보
    item_equipment_preset_2: list[CharacterItemEquipmentItemEquipmentPreset1] = field(default_factory=list)  # 2번 프리셋 장비 정보
    item_equipment_preset_3: list[CharacterItemEquipmentItemEquipmentPreset1] = field(default_factory=list)  # 3번 프리셋 장비 정보
    title: CharacterItemEquipmentTitle | None = None  # 칭호 정보
    medal_shape: CharacterItemEquipmentMedalShape | None = None  # 외형 설정에 등록한 훈장 외형 정보
    dragon_equipment: list[CharacterItemEquipmentDragonEquipment] = field(default_factory=list)  # 에반 드래곤 장비 정보 (에반인 경우 응답)
    mechanic_equipment: list[CharacterItemEquipmentDragonEquipment] = field(default_factory=list)  # 메카닉 장비 정보 (메카닉인 경우 응답)


@dataclass(kw_only=True)
class CharacterItemEquipmentItemEquipment(ApiModel):
    """CharacterItemEquipmentItemEquipment"""
    item_equipment_part: str | None = None  # 장비 부위 명
    item_equipment_slot: str | None = None  # 장비 슬롯 위치
    item_name: str | None = None  # 장비 명
    item_icon: str | None = None  # 장비 아이콘
    item_description: str | None = None  # 장비 설명
    item_shape_name: str | None = None  # 장비 외형
    item_shape_icon: str | None = None  # 장비 외형 아이콘
    item_gender: str | None = None  # 전용 성별
    item_total_option: CharacterItemEquipmentItemEquipmentItemTotalOption | None = None  # 장비 최종 옵션 정보
    item_base_option: CharacterItemEquipmentItemEquipmentItemBaseOption | None = None  # 장비 기본 옵션 정보
    potential_option_flag: str | None = None  # 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
    additional_potential_option_flag: str | None = None  # 에디셔널 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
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
    item_exceptional_option: CharacterItemEquipmentItemEquipmentItemExceptionalOption | None = None  # 장비 특별 옵션 정보
    item_add_option: CharacterItemEquipmentItemEquipmentItemAddOption | None = None  # 장비 추가 옵션
    growth_exp: int | None = None  # 성장 경험치
    growth_level: int | None = None  # 성장 레벨
    scroll_upgrade: str | None = None  # 주문서 횟수
    cuttable_count: str | None = None  # 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
    golden_hammer_flag: str | None = None  # 황금 망치 재련 적용 (1:적용, 이외 미 적용)
    scroll_resilience_count: str | None = None  # 복구 가능 횟수
    scroll_upgradable_count: str | None = None  # 주문서 잔여 횟수
    soul_name: str | None = None  # 소울 명
    soul_option: str | None = None  # 소울 옵션
    soul_pad: str | None = None  # 소울 공격력 증가 옵션
    soul_mad: str | None = None  # 소울 마력 증가 옵션
    soul_active: str | None = None  # 소울 활성 여부 (0:비활성, 1:활성)
    item_etc_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 기타 옵션 정보
    starforce: str | None = None  # 강화 단계
    starforce_scroll_flag: str | None = None  # 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
    item_starforce_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 스타포스 옵션 정보
    special_ring_level: int | None = None  # 특수 반지 레벨
    date_expire: str | None = None  # 장비 유효 기간 (expired:만료, null:무제한) (KST)
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterItemEquipmentItemEquipmentItemTotalOption(ApiModel):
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
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가(%)
    ignore_monster_armor: str | None = None  # 몬스터 방어율 무시(%)
    all_stat: str | None = None  # 올스탯(%)
    damage: str | None = None  # 데미지(%)
    equipment_level_decrease: int | None = None  # 착용 레벨 감소
    max_hp_rate: str | None = None  # 최대 HP(%)
    max_mp_rate: str | None = None  # 최대 MP(%)


@dataclass(kw_only=True)
class CharacterItemEquipmentItemEquipmentItemBaseOption(ApiModel):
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
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가(%)
    ignore_monster_armor: str | None = None  # 몬스터 방어율 무시(%)
    all_stat: str | None = None  # 올스탯(%)
    max_hp_rate: str | None = None  # 최대 HP(%)
    max_mp_rate: str | None = None  # 최대 MP(%)
    base_equipment_level: int | None = None  # 기본 착용 레벨


@dataclass(kw_only=True)
class CharacterItemEquipmentItemEquipmentItemExceptionalOption(ApiModel):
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
class CharacterItemEquipmentItemEquipmentItemAddOption(ApiModel):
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
    boss_damage: str | None = None  # 보스 몬스터 데미지 증가(%)
    damage: str | None = None  # 데미지(%)
    all_stat: str | None = None  # 올스탯(%)
    equipment_level_decrease: int | None = None  # 착용 레벨 감소


@dataclass(kw_only=True)
class CharacterItemEquipmentItemEquipmentItemEtcOption(ApiModel):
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
class CharacterItemEquipmentItemEquipmentPreset1(ApiModel):
    """CharacterItemEquipmentItemEquipmentPreset1"""
    item_equipment_part: str | None = None  # 장비 부위 명
    equipment_slot: str | None = None  # 장비 슬롯 위치
    item_name: str | None = None  # 장비 명
    item_icon: str | None = None  # 장비 아이콘
    item_description: str | None = None  # 장비 설명
    item_shape_name: str | None = None  # 장비 외형
    item_shape_icon: str | None = None  # 장비 외형 아이콘
    item_gender: str | None = None  # 전용 성별
    item_total_option: CharacterItemEquipmentItemEquipmentItemTotalOption | None = None  # 장비 최종 옵션 정보
    item_base_option: CharacterItemEquipmentItemEquipmentItemBaseOption | None = None  # 장비 기본 옵션 정보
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
    item_exceptional_option: CharacterItemEquipmentItemEquipmentItemExceptionalOption | None = None  # 장비 특별 옵션 정보
    item_add_option: CharacterItemEquipmentItemEquipmentItemAddOption | None = None  # 장비 추가 옵션
    growth_exp: int | None = None  # 성장 경험치
    growth_level: int | None = None  # 성장 레벨
    scroll_upgrade: str | None = None  # 주문서 횟수
    cuttable_count: str | None = None  # 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
    golden_hammer_flag: str | None = None  # 황금 망치 재련 적용 (1:적용, 이외 미 적용)
    scroll_resilience_count: str | None = None  # 복구 가능 횟수
    scroll_upgradable_count: str | None = None  # 주문서 잔여 횟수
    soul_name: str | None = None  # 소울 명
    soul_option: str | None = None  # 소울 옵션
    soul_pad: str | None = None  # 소울 공격력 증가 옵션
    soul_mad: str | None = None  # 소울 마력 증가 옵션
    soul_active: str | None = None  # 소울 활성 여부 (0:비활성, 1:활성)
    item_etc_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 기타 옵션 정보
    starforce: str | None = None  # 강화 단계
    starforce_scroll_flag: str | None = None  # 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
    item_starforce_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 스타포스 옵션 정보
    special_ring_level: int | None = None  # 특수 반지 레벨
    date_expire: str | None = None  # 장비 유효 기간 (expired:만료, null:무제한) (KST)
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterItemEquipmentTitle(ApiModel):
    """칭호 정보"""
    preset_no: int | None = None  # 적용 중인 프리셋 번호
    title_name: str | None = None  # 칭호 장비 명
    title_icon: str | None = None  # 칭호 아이콘
    title_description: str | None = None  # 칭호 설명
    date_expire: str | None = None  # 칭호 유효 기간 (expired:만료, null:무제한) (KST)
    date_option_expire: str | None = None  # 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST)
    title_shape_name: str | None = None  # 외형 설정에 등록한 칭호 장비 명
    title_shape_icon: str | None = None  # 외형 설정에 등록한 칭호 아이콘
    title_shape_description: str | None = None  # 외형 설정에 등록한 칭호 설명
    title_preset_1: CharacterItemEquipmentTitleTitlePreset1 | None = None  # 프리셋 1번 칭호 정보
    title_preset_2: CharacterItemEquipmentTitleTitlePreset1 | None = None  # 프리셋 2번 칭호 정보
    title_preset_3: CharacterItemEquipmentTitleTitlePreset1 | None = None  # 프리셋 3번 칭호 정보


@dataclass(kw_only=True)
class CharacterItemEquipmentTitleTitlePreset1(ApiModel):
    """프리셋 1번 칭호 정보"""
    title_name: str | None = None  # 칭호 장비 명
    title_icon: str | None = None  # 칭호 아이콘
    title_description: str | None = None  # 칭호 설명
    date_expire: str | None = None  # 칭호 유효 기간 (KST)
    date_option_expire: str | None = None  # 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST)
    title_shape_name: str | None = None  # 외형 설정에 등록한 칭호 장비 명
    title_shape_icon: str | None = None  # 외형 설정에 등록한 칭호 아이콘
    title_shape_description: str | None = None  # 외형 설정에 등록한 칭호 설명
    disable_flag: str | None = None  # 비활성화 여부


@dataclass(kw_only=True)
class CharacterItemEquipmentMedalShape(ApiModel):
    """외형 설정에 등록한 훈장 외형 정보"""
    medal_shape_name: str | None = None  # 외형 설정에 등록한 훈장 장비 명
    medal_shape_icon: str | None = None  # 외형 설정에 등록한 훈장 아이콘
    medal_shape_description: str | None = None  # 외형 설정에 등록한 훈장 설명
    medal_shape_changed_name: str | None = None  # 외형 설정에 등록한 훈장의 모루 적용 장비 명
    medal_shape_changed_icon: str | None = None  # 외형 설정에 등록한 훈장의 모루 적용 아이콘
    medal_shape_changed_description: str | None = None  # 외형 설정에 등록한 훈장의 모루 적용 훈장 설명


@dataclass(kw_only=True)
class CharacterItemEquipmentDragonEquipment(ApiModel):
    """CharacterItemEquipmentDragonEquipment"""
    item_equipment_part: str | None = None  # 장비 부위 명
    equipment_slot: str | None = None  # 장비 슬롯 위치
    item_name: str | None = None  # 장비 명
    item_icon: str | None = None  # 장비 아이콘
    item_description: str | None = None  # 장비 설명
    item_shape_name: str | None = None  # 장비 외형
    item_shape_icon: str | None = None  # 장비 외형 아이콘
    item_gender: str | None = None  # 전용 성별
    item_total_option: CharacterItemEquipmentItemEquipmentItemTotalOption | None = None  # 장비 최종 옵션 정보
    item_base_option: CharacterItemEquipmentItemEquipmentItemBaseOption | None = None  # 장비 기본 옵션 정보
    equipment_level_increase: int | None = None  # 착용 레벨 증가
    item_exceptional_option: CharacterItemEquipmentDragonEquipmentItemExceptionalOption | None = None  # 장비 특별 옵션 정보
    item_add_option: CharacterItemEquipmentItemEquipmentItemAddOption | None = None  # 장비 추가 옵션
    growth_exp: int | None = None  # 성장 경험치
    growth_level: int | None = None  # 성장 레벨
    scroll_upgrade: str | None = None  # 주문서 횟수
    cuttable_count: str | None = None  # 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
    golden_hammer_flag: str | None = None  # 황금 망치 재련 적용 (1:적용, 이외 미 적용)
    scroll_resilience_count: str | None = None  # 복구 가능 횟수
    scroll_upgradable_count: str | None = None  # 주문서 잔여 횟수
    soul_name: str | None = None  # 소울 명
    soul_option: str | None = None  # 소울 옵션
    item_etc_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 기타 옵션 정보
    starforce: str | None = None  # 강화 단계
    starforce_scroll_flag: str | None = None  # 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
    item_starforce_option: CharacterItemEquipmentItemEquipmentItemEtcOption | None = None  # 장비 스타포스 옵션 정보
    special_ring_level: int | None = None  # 특수 반지 레벨
    date_expire: str | None = None  # 장비 유효 기간 (expired:만료, null:무제한) (KST)
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterItemEquipmentDragonEquipmentItemExceptionalOption(ApiModel):
    """장비 특별 옵션 정보"""
    str_: str | None = field(default=None, metadata={"key": 'str'})  # STR
    dex: str | None = None  # DEX
    int_: str | None = field(default=None, metadata={"key": 'int'})  # INT
    luk: str | None = None  # LUK
    max_hp: str | None = None  # 최대 HP
    max_mp: str | None = None  # 최대 MP
    attack_power: str | None = None  # 공격력
    magic_power: str | None = None  # 마력


@dataclass(kw_only=True)
class CharacterCashItemEquipment(ApiModel):
    """장착 캐시 장비 정보 조회 응답 (/maplestory/v1/character/cashitem-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_gender: str | None = None  # 캐릭터 성별
    character_class: str | None = None  # 캐릭터 직업
    character_look_mode: str | None = None  # 캐릭터 외형 모드(0:일반 모드, 1:제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드)
    world_share_master_label_activate_flag: str | None = None  # 월드 공유 마스터라벨 슬롯 활성화 여부 (0:비활성, 1:활성)
    preset_no: int | None = None  # 적용 중인 캐시 장비 프리셋 번호
    cash_item_equipment_base: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 장착 중인 캐시 장비
    cash_item_equipment_preset_1: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 1번 코디 프리셋
    cash_item_equipment_preset_2: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 2번 코디 프리셋
    cash_item_equipment_preset_3: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 3번 코디 프리셋
    additional_cash_item_equipment_base: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에서 장착 중인 캐시 장비
    additional_cash_item_equipment_preset_1: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 1번 코디 프리셋
    additional_cash_item_equipment_preset_2: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 2번 코디 프리셋
    additional_cash_item_equipment_preset_3: list[CharacterCashItemEquipmentCashItemEquipmentBase] = field(default_factory=list)  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 3번 코디 프리셋
    world_share_master_label_base: list[CharacterCashItemEquipmentWorldShareMasterLabelBase] = field(default_factory=list)  # 월드 공유 마스터라벨 장착 장비


@dataclass(kw_only=True)
class CharacterCashItemEquipmentCashItemEquipmentBase(ApiModel):
    """CharacterCashItemEquipmentCashItemEquipmentBase"""
    cash_item_equipment_part: str | None = None  # 캐시 장비 부위 명
    cash_item_equipment_slot: str | None = None  # 캐시 장비 슬롯 위치
    cash_item_name: str | None = None  # 캐시 장비 명
    cash_item_icon: str | None = None  # 캐시 장비 아이콘
    cash_item_description: str | None = None  # 캐시 장비 설명
    cash_item_option: list[CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 캐시 장비 옵션
    date_expire: str | None = None  # 캐시 장비 유효 기간 (expired:만료, null:무제한) (KST)
    date_option_expire: str | None = None  # 캐시 장비 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    cash_item_label: str | None = None  # 캐시 장비 라벨 정보
    coloring_prism_flag: str | None = None  # 컬러링 프리즘 적용 여부(0:미적용, 1:적용)
    cash_item_coloring_prism: CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism | None = None  # 캐시 장비 컬러링 프리즘 정보
    effect_prism_flag: str | None = None  # 이펙트 프리즘 적용 여부(0:미적용, 1:적용)
    cash_item_effect_prism: CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism | None = None  # 캐시 장비(무기) 이펙트 프리즘 정보 2025년 11월 20일 데이터부터 조회할 수 있습니다.
    item_gender: str | None = None  # 아이템 장착 가능 성별
    skills: list[str] = field(default_factory=list)  # 스킬명
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
    emotion_name: str | None = None  # 표정 합성 정보 2025년 11월 20일 데이터부터 조회할 수 있습니다.
    custom_origin: list[CharacterCashItemEquipmentCashItemEquipmentBaseCustomOrigin] = field(default_factory=list)  # 커스텀 오리진 정보


@dataclass(kw_only=True)
class CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption(ApiModel):
    """CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption"""
    option_type: str | None = None  # 옵션 타입
    option_value: str | None = None  # 옵션 값


@dataclass(kw_only=True)
class CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism(ApiModel):
    """캐시 장비 컬러링 프리즘 정보"""
    color_range: str | None = None  # 컬러링 프리즘 색상 범위
    hue: int | None = None  # 컬러링 프리즘 색조
    saturation: int | None = None  # 컬러링 프리즘 채도
    value: int | None = None  # 컬러링 프리즘 명도
    black_inclusive_flag: str | None = None  # 순수한 검은색도 명도 조절에 포함 여부 (0:미포함, 1:포함)


@dataclass(kw_only=True)
class CharacterCashItemEquipmentCashItemEquipmentBaseCustomOrigin(ApiModel):
    """CharacterCashItemEquipmentCashItemEquipmentBaseCustomOrigin"""
    custom_origin_no: int | None = None  # 커스텀 오리진 번호
    x: str | None = None  # x축 위치
    y: str | None = None  # y축 위치


@dataclass(kw_only=True)
class CharacterCashItemEquipmentWorldShareMasterLabelBase(ApiModel):
    """CharacterCashItemEquipmentWorldShareMasterLabelBase"""
    cash_item_equipment_part: str | None = None  # 캐시 장비 부위 명
    cash_item_equipment_slot: str | None = None  # 캐시 장비 슬롯 위치
    cash_item_name: str | None = None  # 캐시 장비 명
    cash_item_icon: str | None = None  # 캐시 장비 아이콘
    cash_item_description: str | None = None  # 캐시 장비 설명
    cash_item_option: list[CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 캐시 장비의 옵션
    date_expire: str | None = None  # 캐시 장비 유효 기간 (expired:만료, null:무제한) (KST)
    date_option_expire: str | None = None  # 캐시 장비 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    cash_item_label: str | None = None  # 캐시 장비 라벨 정보
    coloring_prism_flag: str | None = None  # 컬러링 프리즘 적용 여부(0:미적용, 1:적용)
    cash_item_coloring_prism: CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism | None = None  # 캐시 장비 컬러링 프리즘 정보
    effect_prism_flag: str | None = None  # 이펙트 프리즘 적용 여부(0:미적용, 1:적용)
    cash_item_effect_prism: CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism | None = None  # 캐시 장비(무기) 이펙트 프리즘 정보 2025년 11월 20일 데이터부터 조회할 수 있습니다.
    item_gender: str | None = None  # 아이템 장착 가능 성별
    skills: list[str] = field(default_factory=list)  # 스킬명
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterSymbolEquipment(ApiModel):
    """장착 심볼 정보 조회 응답 (/maplestory/v1/character/symbol-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    symbol: list[CharacterSymbolEquipmentSymbol] = field(default_factory=list)  # 심볼 정보


@dataclass(kw_only=True)
class CharacterSymbolEquipmentSymbol(ApiModel):
    """CharacterSymbolEquipmentSymbol"""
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
class CharacterSetEffect(ApiModel):
    """적용 세트 효과 정보 조회 응답 (/maplestory/v1/character/set-effect)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    set_effect: list[CharacterSetEffectSetEffect] = field(default_factory=list)  # 세트 효과 정보


@dataclass(kw_only=True)
class CharacterSetEffectSetEffect(ApiModel):
    """CharacterSetEffectSetEffect"""
    set_name: str | None = None  # 세트 효과 명
    total_set_count: int | None = None  # 세트 개수 (럭키 아이템 포함)
    set_effect_info: list[CharacterSetEffectSetEffectSetEffectInfo] = field(default_factory=list)  # 적용 중인 세트 효과 정보
    set_option_full: list[CharacterSetEffectSetEffectSetEffectInfo] = field(default_factory=list)  # 모든 세트 효과 정보


@dataclass(kw_only=True)
class CharacterSetEffectSetEffectSetEffectInfo(ApiModel):
    """CharacterSetEffectSetEffectSetEffectInfo"""
    set_count: int | None = None  # 세트 효과 레벨 (장비 수)
    set_option: str | None = None  # 세트 효과


@dataclass(kw_only=True)
class CharacterBeautyEquipment(ApiModel):
    """장착 헤어, 성형, 피부 정보 조회 응답 (/maplestory/v1/character/beauty-equipment)"""
    date: str | None = None  # 조회 기준일 (KST)
    character_gender: str | None = None  # 캐릭터 성별
    character_class: str | None = None  # 캐릭터 직업
    character_hair: CharacterBeautyEquipmentCharacterHair | None = None  # 캐릭터 헤어 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
    character_face: CharacterBeautyEquipmentCharacterFace | None = None  # 캐릭터 성형 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
    character_skin: CharacterBeautyEquipmentCharacterSkin | None = None  # 캐릭터 피부 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
    additional_character_hair: CharacterBeautyEquipmentCharacterHair | None = None  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 헤어 정보
    additional_character_face: CharacterBeautyEquipmentCharacterFace | None = None  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 성형 정보
    additional_character_skin: CharacterBeautyEquipmentCharacterSkin | None = None  # 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 피부 정보


@dataclass(kw_only=True)
class CharacterBeautyEquipmentCharacterHair(ApiModel):
    """캐릭터 헤어 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)"""
    hair_name: str | None = None  # 헤어 명
    base_color: str | None = None  # 헤어 베이스 컬러
    mix_color: str | None = None  # 헤어 믹스 컬러
    mix_rate: str | None = None  # 헤어 믹스 컬러의 염색 비율
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterBeautyEquipmentCharacterFace(ApiModel):
    """캐릭터 성형 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)"""
    face_name: str | None = None  # 성형 명
    base_color: str | None = None  # 성형 베이스 컬러
    mix_color: str | None = None  # 성형 믹스 컬러
    mix_rate: str | None = None  # 성형 믹스 컬러의 염색 비율
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterBeautyEquipmentCharacterSkin(ApiModel):
    """캐릭터 피부 정보 (제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)"""
    skin_name: str | None = None  # 피부 명
    color_style: str | None = None  # 색상 계열
    hue: int | None = None  # 피부 색조
    saturation: int | None = None  # 피부 채도
    brightness: int | None = None  # 피부 명도


@dataclass(kw_only=True)
class CharacterAndroidEquipment(ApiModel):
    """장착 안드로이드 정보 조회 응답 (/maplestory/v1/character/android-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    android_name: str | None = None  # 안드로이드 명
    android_nickname: str | None = None  # 안드로이드 닉네임
    android_icon: str | None = None  # 안드로이드 아이콘
    android_description: str | None = None  # 안드로이드 아이템 설명
    android_hair: CharacterBeautyEquipmentCharacterHair | None = None  # 안드로이드 헤어 정보
    android_face: CharacterBeautyEquipmentCharacterFace | None = None  # 안드로이드 성형 정보
    android_skin: CharacterBeautyEquipmentCharacterSkin | None = None  # 안드로이드 피부 정보
    android_cash_item_equipment: list[CharacterAndroidEquipmentAndroidCashItemEquipment] = field(default_factory=list)  # 안드로이드 캐시 아이템 장착 정보
    android_ear_sensor_clip_flag: str | None = None  # 안드로이드 이어센서 클립 적용 여부
    android_gender: str | None = None  # 안드로이드 성별
    android_grade: str | None = None  # 안드로이드 등급
    android_non_humanoid_flag: str | None = None  # 비인간형 안드로이드 여부
    android_shop_usable_flag: str | None = None  # 잡화상점 기능 이용 가능 여부
    preset_no: int | None = None  # 적용 중인 장비 프리셋 번호(number)
    android_preset_1: CharacterAndroidEquipmentAndroidPreset1 | None = None  # 1번 프리셋 안드로이드 정보
    android_preset_2: CharacterAndroidEquipmentAndroidPreset1 | None = None  # 2번 프리셋 안드로이드 정보
    android_preset_3: CharacterAndroidEquipmentAndroidPreset1 | None = None  # 3번 프리셋 안드로이드 정보


@dataclass(kw_only=True)
class CharacterAndroidEquipmentAndroidCashItemEquipment(ApiModel):
    """CharacterAndroidEquipmentAndroidCashItemEquipment"""
    cash_item_equipment_part: str | None = None  # 안드로이드 캐시 아이템 부위 명
    cash_item_equipment_slot: str | None = None  # 안드로이드 캐시 아이템 슬롯 위치
    cash_item_name: str | None = None  # 안드로이드 캐시 아이템 명
    cash_item_icon: str | None = None  # 안드로이드 캐시 아이템 아이콘
    cash_item_description: str | None = None  # 안드로이드 캐시 아이템 설명
    cash_item_option: list[CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 안드로이드 캐시 아이템 옵션
    date_expire: str | None = None  # 안드로이드 캐시 아이템 유효 기간 (expired:만료, null:무제한) (KST)
    date_option_expire: str | None = None  # 안드로이드 캐시 아이템 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    cash_item_label: str | None = None  # 안드로이드 캐시 아이템 라벨 정보 (스페셜라벨, 레드라벨, 블랙라벨, 마스터라벨)
    cash_item_coloring_prism: CharacterAndroidEquipmentAndroidCashItemEquipmentCashItemColoringPrism | None = None  # 안드로이드 캐시 아이템 컬러링 프리즘 정보
    android_item_gender: str | None = None  # 아이템 장착 가능 성별
    freestyle_flag: str | None = None  # 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)


@dataclass(kw_only=True)
class CharacterAndroidEquipmentAndroidCashItemEquipmentCashItemColoringPrism(ApiModel):
    """안드로이드 캐시 아이템 컬러링 프리즘 정보"""
    color_range: str | None = None  # 컬러링 프리즘 색상 범위
    hue: int | None = None  # 컬러링 프리즘 색조
    saturation: int | None = None  # 컬러링 프리즘 채도
    value: int | None = None  # 컬러링 프리즘 명도


@dataclass(kw_only=True)
class CharacterAndroidEquipmentAndroidPreset1(ApiModel):
    """1번 프리셋 안드로이드 정보"""
    android_name: str | None = None  # 안드로이드 명
    android_nickname: str | None = None  # 안드로이드 닉네임
    android_icon: str | None = None  # 안드로이드 아이콘
    android_description: str | None = None  # 안드로이드 아이템 설명
    android_gender: str | None = None  # 안드로이드 성별
    android_grade: str | None = None  # 안드로이드 등급
    android_skin: CharacterBeautyEquipmentCharacterSkin | None = None  # 안드로이드 피부 정보
    android_hair: CharacterBeautyEquipmentCharacterHair | None = None  # 안드로이드 헤어 정보
    android_face: CharacterBeautyEquipmentCharacterFace | None = None  # 안드로이드 성형 정보
    android_ear_sensor_clip_flag: str | None = None  # 안드로이드 이어센서 클립 적용 여부
    android_non_humanoid_flag: str | None = None  # 비인간형 안드로이드 여부
    android_shop_usable_flag: str | None = None  # 잡화상점 기능 이용 가능 여부


@dataclass(kw_only=True)
class CharacterPetEquipment(ApiModel):
    """장착 펫 정보 조회 응답 (/maplestory/v1/character/pet-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    pet_activate_flag: str | None = None  # 활성화된 펫 유형 (0:캐릭터 펫, 1:월드 공유 펫)
    pet_1_name: str | None = None  # 펫1 명
    pet_1_nickname: str | None = None  # 펫1 닉네임
    pet_1_icon: str | None = None  # 펫1 아이콘
    pet_1_description: str | None = None  # 펫1 설명
    pet_1_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 펫1 장착 정보
    pet_1_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 펫1 펫 버프 자동스킬 정보
    pet_1_pet_type: str | None = None  # 펫1 원더 펫 종류
    pet_1_skill: list[str] = field(default_factory=list)  # 펫1 펫 보유 스킬
    pet_1_date_expire: str | None = None  # 펫1 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    pet_1_appearance: str | None = None  # 펫1 외형
    pet_1_appearance_icon: str | None = None  # 펫1 외형 아이콘
    pet_2_name: str | None = None  # 펫2 명
    pet_2_nickname: str | None = None  # 펫2 닉네임
    pet_2_icon: str | None = None  # 펫2 아이콘
    pet_2_description: str | None = None  # 펫2 설명
    pet_2_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 펫2 장착 정보
    pet_2_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 펫2 펫 버프 자동 스킬 정보
    pet_2_pet_type: str | None = None  # 펫2 원더 펫 종류
    pet_2_skill: list[str] = field(default_factory=list)  # 펫2 펫 보유 스킬
    pet_2_date_expire: str | None = None  # 펫2 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    pet_2_appearance: str | None = None  # 펫2 외형
    pet_2_appearance_icon: str | None = None  # 펫2 외형 아이콘
    pet_3_name: str | None = None  # 펫3 명
    pet_3_nickname: str | None = None  # 펫3 닉네임
    pet_3_icon: str | None = None  # 펫3 아이콘
    pet_3_description: str | None = None  # 펫3 설명
    pet_3_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 펫3 장착 정보
    pet_3_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 펫3 펫 버프 자동 스킬 정보
    pet_3_pet_type: str | None = None  # 펫3 원더 펫 종류
    pet_3_skill: list[str] = field(default_factory=list)  # 펫3 펫 보유 스킬
    pet_3_date_expire: str | None = None  # 펫3 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    pet_3_appearance: str | None = None  # 펫3 외형
    pet_3_appearance_icon: str | None = None  # 펫3 외형 아이콘
    world_share_pet_1_name: str | None = None  # 월드 공유 펫1 명
    world_share_pet_1_nickname: str | None = None  # 월드 공유 펫1 닉네임
    world_share_pet_1_icon: str | None = None  # 월드 공유 펫1 아이콘
    world_share_pet_1_description: str | None = None  # 월드 공유 펫1 설명
    world_share_pet_1_pet_type: str | None = None  # 월드 공유 펫1 원더 펫 종류
    world_share_pet_1_equipment_preset_no: int | None = None  # 월드 공유 펫1 장착 프리셋 번호
    world_share_pet_1_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 월드 공유 펫1 장착 정보
    world_share_pet_1_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 월드 공유 펫1 버프 자동스킬 정보
    world_share_pet_1_skill: list[str] = field(default_factory=list)  # 월드 공유 펫1 펫 보유 스킬
    world_share_pet_1_date_expire: str | None = None  # 월드 공유 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_1_appearance: str | None = None  # 월드 공유 펫1 외형 명
    world_share_pet_1_appearance_icon: str | None = None  # 월드 공유 펫1 외형 아이콘
    world_share_pet_2_name: str | None = None  # 월드 공유 펫2 명
    world_share_pet_2_nickname: str | None = None  # 월드 공유 펫2 닉네임
    world_share_pet_2_icon: str | None = None  # 월드 공유 펫2 아이콘
    world_share_pet_2_description: str | None = None  # 월드 공유 펫2 설명
    world_share_pet_2_pet_type: str | None = None  # 월드 공유 펫2 원더 펫 종류
    world_share_pet_2_equipment_preset_no: int | None = None  # 월드 공유 펫2 장착 프리셋 번호
    world_share_pet_2_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 월드 공유 펫2 장착 정보
    world_share_pet_2_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 월드 공유 펫2 버프 자동스킬 정보
    world_share_pet_2_skill: list[str] = field(default_factory=list)  # 월드 공유 펫2 펫 보유 스킬
    world_share_pet_2_date_expire: str | None = None  # 월드 공유 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_2_appearance: str | None = None  # 월드 공유 펫2 외형 명
    world_share_pet_2_appearance_icon: str | None = None  # 월드 공유 펫2 외형 아이콘
    world_share_pet_3_name: str | None = None  # 월드 공유 펫3 명
    world_share_pet_3_nickname: str | None = None  # 월드 공유 펫3 닉네임
    world_share_pet_3_icon: str | None = None  # 월드 공유 펫3 아이콘
    world_share_pet_3_description: str | None = None  # 월드 공유 펫3 설명
    world_share_pet_3_pet_type: str | None = None  # 월드 공유 펫3 원더 펫 종류
    world_share_pet_3_equipment_preset_no: int | None = None  # 월드 공유 펫3 장착 프리셋 번호
    world_share_pet_3_equipment: CharacterPetEquipmentPet1Equipment | None = None  # 월드 공유 펫3 장착 정보
    world_share_pet_3_auto_skill: CharacterPetEquipmentPet1AutoSkill | None = None  # 월드 공유 펫3 버프 자동스킬 정보
    world_share_pet_3_skill: list[str] = field(default_factory=list)  # 월드 공유 펫3 펫 보유 스킬
    world_share_pet_3_date_expire: str | None = None  # 월드 공유 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    world_share_pet_3_appearance: str | None = None  # 월드 공유 펫3 외형 명
    world_share_pet_3_appearance_icon: str | None = None  # 월드 공유 펫3 외형 아이콘
    world_share_pet_equipment_preset: CharacterPetEquipmentWorldSharePetEquipmentPreset | None = None  # 월드 펫 장착 아이템 프리셋 정보
    petite_luna_pet_skill: list[CharacterPetEquipmentPetiteLunaPetSkill] = field(default_factory=list)  # 루나 쁘띠 펫 스킬 정보


@dataclass(kw_only=True)
class CharacterPetEquipmentPet1Equipment(ApiModel):
    """펫1 장착 정보"""
    item_name: str | None = None  # 아이템 명
    item_icon: str | None = None  # 아이템 아이콘
    item_description: str | None = None  # 아이템 설명
    item_option: list[CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 아이템 표기상 옵션
    scroll_upgrade: int | None = None  # 주문서 횟수
    scroll_upgradable: int | None = None  # 주문서 잔여 횟수
    item_shape: str | None = None  # 아이템 외형
    item_shape_icon: str | None = None  # 아이템 외형 아이콘
    item_date_expire: str | None = None  # 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)


@dataclass(kw_only=True)
class CharacterPetEquipmentPet1AutoSkill(ApiModel):
    """펫1 펫 버프 자동스킬 정보"""
    skill_1: str | None = None  # 첫 번째 슬롯에 등록된 자동 스킬
    skill_1_icon: str | None = None  # 첫 번째 슬롯에 등록된 자동 스킬 아이콘
    skill_2: str | None = None  # 두 번째 슬롯에 등록된 자동 스킬
    skill_2_icon: str | None = None  # 두 번째 슬롯에 등록된 자동 스킬 아이콘


@dataclass(kw_only=True)
class CharacterPetEquipmentWorldSharePetEquipmentPreset(ApiModel):
    """월드 펫 장착 아이템 프리셋 정보"""
    preset_no: int | None = None  # 프리셋 번호
    slot_no: int | None = None  # 장착 슬롯 번호
    item_name: str | None = None  # 아이템 명
    item_icon: str | None = None  # 아이템 아이콘
    item_description: str | None = None  # 아이템 설명
    item_option: list[CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption] = field(default_factory=list)  # 아이템의 표기상 옵션
    scroll_upgrade: int | None = None  # 주문서 횟수
    scroll_upgradable: int | None = None  # 주문서 잔여 횟수
    item_shape: str | None = None  # 아이템 외형 명
    item_shape_icon: str | None = None  # 아이템 외형 아이콘
    item_date_expire: str | None = None  # 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)


@dataclass(kw_only=True)
class CharacterPetEquipmentPetiteLunaPetSkill(ApiModel):
    """CharacterPetEquipmentPetiteLunaPetSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_effect: str | None = None  # 스킬 효과 설명
    skill_icon: str | None = None  # 스킬 아이콘


@dataclass(kw_only=True)
class CharacterSkill(ApiModel):
    """스킬 정보 조회 응답 (/maplestory/v1/character/skill)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    character_skill_grade: str | None = None  # 스킬 전직 차수
    character_skill: list[CharacterSkillCharacterSkill] = field(default_factory=list)  # 스킬 정보


@dataclass(kw_only=True)
class CharacterSkillCharacterSkill(ApiModel):
    """CharacterSkillCharacterSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: int | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 레벨 별 효과 설명
    skill_effect_next: str | None = None  # 다음 스킬 레벨 효과 설명
    skill_icon: str | None = None  # 스킬 아이콘
    cutin_name: str | None = None  # 컷인 이펙트 명
    cutin_description: str | None = None  # 컷인 이펙트 설명
    cutin_icon: str | None = None  # 컷인 이펙트 아이콘


@dataclass(kw_only=True)
class CharacterLinkSkill(ApiModel):
    """장착 링크 스킬 정보 조회 응답 (/maplestory/v1/character/link-skill)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    character_link_skill: list[CharacterLinkSkillCharacterLinkSkill] = field(default_factory=list)  # 링크 스킬 정보
    character_link_skill_preset_1: list[CharacterLinkSkillCharacterLinkSkillPreset1] = field(default_factory=list)  # 링크 스킬 1번 프리셋 정보
    character_link_skill_preset_2: list[CharacterLinkSkillCharacterLinkSkillPreset1] = field(default_factory=list)  # 링크 스킬 2번 프리셋 정보
    character_link_skill_preset_3: list[CharacterLinkSkillCharacterLinkSkillPreset1] = field(default_factory=list)  # 링크 스킬 3번 프리셋 정보
    character_owned_link_skill: CharacterLinkSkillCharacterLinkSkillPreset1 | None = None  # 내 링크 스킬 정보
    character_owned_link_skill_preset_1: CharacterLinkSkillCharacterLinkSkillPreset1 | None = None  # 내 링크 스킬 1번 프리셋 정보
    character_owned_link_skill_preset_2: CharacterLinkSkillCharacterLinkSkillPreset1 | None = None  # 내 링크 스킬 2번 프리셋 정보
    character_owned_link_skill_preset_3: CharacterLinkSkillCharacterLinkSkillPreset1 | None = None  # 내 링크 스킬 3번 프리셋 정보


@dataclass(kw_only=True)
class CharacterLinkSkillCharacterLinkSkill(ApiModel):
    """CharacterLinkSkillCharacterLinkSkill"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: int | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 효과
    skill_effect_next: str | None = None  # 다음 레벨의 스킬 효과
    skill_icon: str | None = None  # 스킬 아이콘


@dataclass(kw_only=True)
class CharacterLinkSkillCharacterLinkSkillPreset1(ApiModel):
    """CharacterLinkSkillCharacterLinkSkillPreset1"""
    skill_name: str | None = None  # 스킬 명
    skill_description: str | None = None  # 스킬 설명
    skill_level: int | None = None  # 스킬 레벨
    skill_effect: str | None = None  # 스킬 효과
    skill_icon: str | None = None  # 스킬 아이콘


@dataclass(kw_only=True)
class CharacterVMatrix(ApiModel):
    """V매트릭스 정보 조회 응답 (/maplestory/v1/character/vmatrix)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    character_v_core_equipment: list[CharacterVMatrixCharacterVCoreEquipment] = field(default_factory=list)  # V코어 정보
    character_v_matrix_remain_slot_upgrade_point: int | None = None  # 캐릭터 잔여 매트릭스 강화 포인트
    character_v_core_equipment_preset_1: list[CharacterVMatrixCharacterVCoreEquipmentPreset1] = field(default_factory=list)  # 프리셋 1의 V코어 정보
    character_v_core_equipment_preset_2: list[CharacterVMatrixCharacterVCoreEquipmentPreset1] = field(default_factory=list)  # 프리셋 2의 V코어 정보
    character_v_core_equipment_preset_3: list[CharacterVMatrixCharacterVCoreEquipmentPreset1] = field(default_factory=list)  # 프리셋 3의 V코어 정보
    character_v_core_equipment_preset_4: list[CharacterVMatrixCharacterVCoreEquipmentPreset1] = field(default_factory=list)  # 프리셋 4의 V코어 정보
    character_v_core_equipment_preset_5: list[CharacterVMatrixCharacterVCoreEquipmentPreset1] = field(default_factory=list)  # 프리셋 5의 V코어 정보


@dataclass(kw_only=True)
class CharacterVMatrixCharacterVCoreEquipment(ApiModel):
    """CharacterVMatrixCharacterVCoreEquipment"""
    slot_id: str | None = None  # 슬롯 인덱스
    slot_level: int | None = None  # 슬롯 레벨 - 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    v_core_name: str | None = None  # 코어 명
    v_core_type: str | None = None  # 코어 타입
    v_core_level: int | None = None  # 코어 레벨
    v_core_skill_1: str | None = None  # 코어에 해당하는 스킬 명 - 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    v_core_skill_2: str | None = None  # (강화 코어인 경우) 코어에 해당하는 두 번째 스킬 명 - 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    v_core_skill_3: str | None = None  # (강화 코어인 경우) 코어에 해당하는 세 번째 스킬 명 - 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.


@dataclass(kw_only=True)
class CharacterVMatrixCharacterVCoreEquipmentPreset1(ApiModel):
    """CharacterVMatrixCharacterVCoreEquipmentPreset1"""
    v_core_name: str | None = None  # 코어 명
    v_core_type: str | None = None  # 코어 타입
    v_core_level: int | None = None  # 코어의 레벨


@dataclass(kw_only=True)
class CharacterHexaMatrix(ApiModel):
    """HEXA 코어 정보 조회 응답 (/maplestory/v1/character/hexamatrix)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_hexa_core_equipment: list[CharacterHexaMatrixCharacterHexaCoreEquipment] = field(default_factory=list)  # HEXA 코어 정보


@dataclass(kw_only=True)
class CharacterHexaMatrixCharacterHexaCoreEquipment(ApiModel):
    """CharacterHexaMatrixCharacterHexaCoreEquipment"""
    hexa_core_name: str | None = None  # 코어 명
    hexa_core_level: int | None = None  # 코어 레벨
    hexa_core_event_level: int | None = None  # 코어 이벤트 레벨
    hexa_core_type: str | None = None  # 코어 타입
    linked_skill: list[CharacterHexaMatrixCharacterHexaCoreEquipmentLinkedSkill] = field(default_factory=list)  # 연결된 스킬


@dataclass(kw_only=True)
class CharacterHexaMatrixCharacterHexaCoreEquipmentLinkedSkill(ApiModel):
    """CharacterHexaMatrixCharacterHexaCoreEquipmentLinkedSkill"""
    hexa_skill_id: str | None = None  # HEXA 스킬 명


@dataclass(kw_only=True)
class CharacterHexaMatrixStat(ApiModel):
    """HEXA 매트릭스 설정 HEXA 스탯 정보 조회 응답 (/maplestory/v1/character/hexamatrix-stat)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    character_hexa_stat_core: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 I 코어 정보
    character_hexa_stat_core_2: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 II 코어 정보
    character_hexa_stat_core_3: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # HEXA 스탯 III 코어 정보
    preset_hexa_stat_core: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # 프리셋 HEXA 스탯 I 코어 정보
    preset_hexa_stat_core_2: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # 프리셋 HEXA 스탯 II 코어 정보
    preset_hexa_stat_core_3: list[CharacterHexaMatrixStatCharacterHexaStatCore] = field(default_factory=list)  # 프리셋 HEXA 스탯 III 코어 정보


@dataclass(kw_only=True)
class CharacterHexaMatrixStatCharacterHexaStatCore(ApiModel):
    """CharacterHexaMatrixStatCharacterHexaStatCore"""
    slot_id: str | None = None  # 슬롯 인덱스
    main_stat_name: str | None = None  # 메인 스탯 명
    sub_stat_name_1: str | None = None  # 첫 번째 서브 명
    sub_stat_name_2: str | None = None  # 두 번째 서브 명
    main_stat_level: int | None = None  # 메인 스탯 레벨
    sub_stat_level_1: int | None = None  # 첫 번째 서브 레벨
    sub_stat_level_2: int | None = None  # 두 번째 서브 레벨
    stat_grade: int | None = None  # 스탯 코어 등급


@dataclass(kw_only=True)
class CharacterDojang(ApiModel):
    """무릉도장 최고 기록 정보 조회 응답 (/maplestory/v1/character/dojang)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    world_name: str | None = None  # 월드 명
    dojang_best_floor: int | None = None  # 무릉도장 최고 기록 층수
    date_dojang_record: str | None = None  # 무릉도장 최고 기록 달성 일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    dojang_best_time: int | None = None  # 무릉도장 최고 층수 클리어에 걸린 시간 (초)


@dataclass(kw_only=True)
class CharacterOtherStat(ApiModel):
    """기타 능력치 영향 요소 정보 조회 응답 (/maplestory/v1/character/other-stat)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    other_stat: list[CharacterOtherStatOtherStat] = field(default_factory=list)  # 능력치에 영향을 주는 요소 및 스탯 정보


@dataclass(kw_only=True)
class CharacterOtherStatOtherStat(ApiModel):
    """CharacterOtherStatOtherStat"""
    other_stat_type: str | None = None  # 스탯 타입
    stat_info: list[CharacterStatFinalStat] = field(default_factory=list)  # 스탯 정보


@dataclass(kw_only=True)
class RingExchangeSkillEquipment(ApiModel):
    """링 익스체인지 스킬 등록 장비 조회 응답 (/maplestory/v1/character/ring-exchange-skill-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    special_ring_exchange_name: str | None = None  # 링 익스체인지에 등록된 특수 반지
    special_ring_exchange_level: int | None = None  # 링 익스체인지에 등록된 특수 반지 레벨
    special_ring_exchange_icon: str | None = None  # 링 익스체인지에 등록된 특수 반지 아이콘
    special_ring_exchange_description: str | None = None  # 링 익스체인지에 등록된 특수 반지 설명


@dataclass(kw_only=True)
class RingReserveSkillEquipment(ApiModel):
    """예비 특수 반지 장착 정보 조회 응답 (/maplestory/v1/character/ring-reserve-skill-equipment)"""
    date: str | None = None  # 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
    character_class: str | None = None  # 캐릭터 직업
    special_ring_reserve_name: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지
    special_ring_reserve_level: int | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 레벨
    special_ring_reserve_icon: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 아이콘
    special_ring_reserve_description: str | None = None  # 예비 특수 반지 슬롯에 장착한 특수 반지 설명
