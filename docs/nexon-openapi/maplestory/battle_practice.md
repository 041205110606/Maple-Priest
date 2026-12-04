# 메이플스토리 연무장 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/battle_practice.yaml](specs/battle_practice.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/59_ko_script20261022041825.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/battle_practice.py`

## 공통 안내

- 메이플스토리 게임 데이터는 평균 15분 후 확인 가능합니다.
- 게임 콘텐츠 변경으로 ocid가 변경될 수 있습니다. ocid 기반 서비스 갱신 시 유의해 주시길 바랍니다.
- 해당 API는 메이플스토리 한국의 데이터가 제공됩니다.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`BATTLE_PRACTICE_REPLAY_ID`](#battle_practice_replay_id) | `GET /maplestory/v1/battle-practice/replay-id` | 연무장 리플레이 식별자 조회 | `ReplayId` |
| [`BATTLE_PRACTICE_RESULT`](#battle_practice_result) | `GET /maplestory/v1/battle-practice/result` | 연무장 측정 결과 정보 조회 | `BattlePracticeResult` |
| [`BATTLE_PRACTICE_SKILL_TIMELINE`](#battle_practice_skill_timeline) | `GET /maplestory/v1/battle-practice/skill-timeline` | 연무장 스킬 사용 내역 조회 | `SkillTimeline` |
| [`BATTLE_PRACTICE_CHARACTER_INFO`](#battle_practice_character_info) | `GET /maplestory/v1/battle-practice/character-info` | 연무장 입장 시 캐릭터 능력치 관련 정보 조회 | `BattlePracticeCharacterInfo` |

<a id="battle_practice_replay_id"></a>
## 연무장 리플레이 식별자 조회 — `BATTLE_PRACTICE_REPLAY_ID`

`GET https://open.api.nexon.com/maplestory/v1/battle-practice/replay-id` · 응답: `schemas.battle_practice.ReplayId`

캐릭터의 연무장 리플레이 식별자를 조회합니다.
리플레이를 등록한 캐릭터에 대해서만 조회가 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.BATTLE_PRACTICE_REPLAY_ID, api_key, ocid='<ocid>')  # → schemas.battle_practice.ReplayId
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/battle-practice/replay-id?ocid=<ocid>"
```

### 응답 필드 (`ReplayId`)

- `replay_list` *ReplayIdReplayList[]* — 리플레이 목록
  - `period_no` *integer* — 기간 번호 (연무장 초기화 시마다 1씩 증가됩니다.)
  - `register_date` *string* — 리플레이 등록 일시 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
  - `replay_id` *string* — 연무장 리플레이 고유 식별자

<a id="battle_practice_result"></a>
## 연무장 측정 결과 정보 조회 — `BATTLE_PRACTICE_RESULT`

`GET https://open.api.nexon.com/maplestory/v1/battle-practice/result` · 응답: `schemas.battle_practice.BattlePracticeResult`

연무장 측정 결과 정보를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `replay_id` | `replay_id` | query | O | 연무장 리플레이 고유 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.BATTLE_PRACTICE_RESULT, api_key, replay_id='<replay_id>')  # → schemas.battle_practice.BattlePracticeResult
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/battle-practice/result?replay_id=<replay_id>"
```

### 응답 필드 (`BattlePracticeResult`)

- `register_date` *string* — 리플레이 등록 일시 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
- `total_play_time` *integer* — 총 연무 시간 (ms)
- `total_damage` *integer* — 총합 데미지
- `total_dps` *integer* — 초당 평균 데미지
- `end_type` *string* — 종료 타입 (1:자동 종료, 2:수동 종료, 3:시간 초과, 9:기타 종료)
- `like_count` *integer* — 리플레이 추천 수
- `skill_statistic` *BattlePracticeResultSkillStatistic[]* — 스킬 단위 전투 분석 정보
  - `skill_name` *string* — 스킬 명
  - `damage` *integer* — 누적 데미지
  - `damage_percent` *string* — 데미지 점유율
  - `dps` *integer* — 초당 평균 데미지
  - `use_count` *integer* — 사용 횟수
  - `damage_per_use` *integer* — 1회당 평균 데미지
  - `attack_count` *integer* — 공격 횟수
  - `max_damage` *integer* — 최대 데미지(1타)
  - `min_damage` *integer* — 최소 데미지(1타)

<a id="battle_practice_skill_timeline"></a>
## 연무장 스킬 사용 내역 조회 — `BATTLE_PRACTICE_SKILL_TIMELINE`

`GET https://open.api.nexon.com/maplestory/v1/battle-practice/skill-timeline` · 응답: `schemas.battle_practice.SkillTimeline`

연무장 진행 간 스킬 사용 내역을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `replay_id` | `replay_id` | query | O | 연무장 리플레이 고유 식별자 |
| `page_no` | `page_no` | query |  | 페이지 번호 (미입력 시 1페이지 조회) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.BATTLE_PRACTICE_SKILL_TIMELINE, api_key, replay_id='<replay_id>')  # → schemas.battle_practice.SkillTimeline
# 선택 인자: page_no
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/battle-practice/skill-timeline?replay_id=<replay_id>"
```

### 응답 필드 (`SkillTimeline`)

- `page_no` *integer* — 조회된 페이지 번호
- `total_page_no` *integer* — 전체 페이지 번호
- `skill_timeline` *SkillTimelineSkillTimeline[]* — 스킬 타임라인 정보
  - `elapse_time` *integer* — 연무 시작 후 경과 시간 (ms)
  - `skill_name` *string* — 사용 스킬 명
  - `hexa_skill_specificity_flag` *string* — 헥사 스킬 특성 여부 (0:그 외 스킬, 1:오리진 스킬, 2:어센트 스킬)
  - `sequence_name` *string* — 시퀀스 명
  - `sequence_key` *string* — 시퀀스 키

<a id="battle_practice_character_info"></a>
## 연무장 입장 시 캐릭터 능력치 관련 정보 조회 — `BATTLE_PRACTICE_CHARACTER_INFO`

`GET https://open.api.nexon.com/maplestory/v1/battle-practice/character-info` · 응답: `schemas.battle_practice.BattlePracticeCharacterInfo`

연무장 입장 시의 캐릭터 능력치 관련 정보를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `replay_id` | `replay_id` | query | O | 연무장 리플레이 고유 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.BATTLE_PRACTICE_CHARACTER_INFO, api_key, replay_id='<replay_id>')  # → schemas.battle_practice.BattlePracticeCharacterInfo
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/battle-practice/character-info?replay_id=<replay_id>"
```

### 응답 필드 (`BattlePracticeCharacterInfo`)

- `basic_object` *BattlePracticeCharacterInfoBasicObject* — 기본 정보
  - `character_name` *string* — 캐릭터 명
  - `character_level` *integer* — 캐릭터 레벨
  - `character_class` *string* — 캐릭터 직업
  - `character_class_level` *string* — 캐릭터 전직 차수
  - `character_image` *string* — 캐릭터 이미지 URL
- `stat_object` *BattlePracticeCharacterInfoStatObject* — 스탯 관련 정보
  - `basic_stat_object` *BattlePracticeCharacterInfoStatObjectBasicStatObject* — 스탯 정보
    - `final_stat` *BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat[]* — 현재 스탯 정보
      - `stat_name` *string* — 스탯 명
      - `stat_value` *string* — 스탯 값
  - `symbol_stat_object` *BattlePracticeCharacterInfoStatObjectSymbolStatObject* — 장착 심볼 정보
    - `symbol` *BattlePracticeCharacterInfoStatObjectSymbolStatObjectSymbol[]* — 심볼 정보
      - `symbol_name` *string* — 심볼 명
      - `symbol_icon` *string* — 심볼 아이콘
      - `symbol_description` *string* — 심볼 설명
      - `symbol_other_effect_description` *string* — 심볼 부가 효과 설명
      - `symbol_force` *string* — 심볼로 인한 증가 수치
      - `symbol_level` *integer* — 심볼 레벨
      - `symbol_str` *string* — 심볼로 증가한 힘
      - `symbol_dex` *string* — 심볼로 증가한 민첩
      - `symbol_int` *string* — 심볼로 증가한 지력
      - `symbol_luk` *string* — 심볼로 증가한 운
      - `symbol_hp` *string* — 심볼로 증가한 체력
      - `symbol_drop_rate` *string* — 심볼로 증가한 아이템 드롭률
      - `symbol_meso_rate` *string* — 심볼로 증가한 메소 획득량
      - `symbol_exp_rate` *string* — 심볼로 증가한 경험치 획득량
      - `symbol_growth_count` *integer* — 현재 보유 성장치
      - `symbol_require_growth_count` *integer* — 성장 시 필요한 성장치
  - `other_stat_object` *BattlePracticeCharacterInfoStatObjectOtherStatObject* — 기타 능력치 영향 요소
    - `other_stat` *BattlePracticeCharacterInfoStatObjectOtherStatObjectOtherStat[]* — 능력치에 영향을 주는 요소 및 스탯 정보
      - `other_stat_type` *string* — 스탯 타입
      - `stat_info` *BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat[]* — 스탯 정보
        - (구조는 위의 `BattlePracticeCharacterInfoStatObjectBasicStatObjectFinalStat` 과 같음)
- `hyper_stat_object` *BattlePracticeCharacterInfoHyperStatObject* — 하이퍼 스탯 정보
  - `hyper_stat` *BattlePracticeCharacterInfoHyperStatObjectHyperStat[]* — 하이퍼 스탯 정보
    - `stat_type` *string* — 스탯 종류
    - `stat_level` *integer* — 스탯 레벨
    - `stat_increase` *string* — 스탯 상승량
- `propensity_object` *BattlePracticeCharacterInfoPropensityObject* — 성향 정보
  - `charisma_level` *integer* — 카리스마 레벨
  - `sensibility_level` *integer* — 감성 레벨
  - `insight_level` *integer* — 통찰력 레벨
  - `willingness_level` *integer* — 의지 레벨
  - `handicraft_level` *integer* — 손재주 레벨
  - `charm_level` *integer* — 매력 레벨
- `ability_object` *BattlePracticeCharacterInfoAbilityObject* — 어빌리티 정보
  - `ability_info` *BattlePracticeCharacterInfoAbilityObjectAbilityInfo[]* — 어빌리티 정보
    - `ability_no` *string* — 어빌리티 번호
    - `ability_grade` *string* — 어빌리티 등급
    - `ability_value` *string* — 어빌리티 옵션 및 수치
- `item_object` *BattlePracticeCharacterInfoItemObject* — 장착 장비(캐시 장비 제외) 정보
  - `item_equipment_object` *BattlePracticeCharacterInfoItemObjectItemEquipmentObject* — 장착 장비 정보
    - `item_equipment` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipment[]* — 장비 정보
      - `item_equipment_part` *string* — 장비 부위 명
      - `item_equipment_slot` *string* — 장비 슬롯 위치
      - `item_name` *string* — 장비 명
      - `item_icon` *string* — 장비 아이콘
      - `item_description` *string* — 장비 설명
      - `item_shape_name` *string* — 장비 외형
      - `item_shape_icon` *string* — 장비 외형 아이콘
      - `item_gender` *string* — 전용 성별
      - `item_total_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption* — 장비 최종 옵션 정보
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
        - `armor` *string* — 방어력
        - `speed` *string* — 이동속도
        - `jump` *string* — 점프력
        - `boss_damage` *string* — 보스 몬스터 데미지 증가 (%)
        - `ignore_monster_armor` *string* — 몬스터 방어율 무시(%)
        - `all_stat` *string* — 올스탯(%)
        - `damage` *string* — 데미지(%)
        - `equipment_level_decrease` *integer* — 착용 레벨 감소
        - `max_hp_rate` *string* — 최대 HP(%)
        - `max_mp_rate` *string* — 최대 MP(%)
      - `item_base_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption* — 장비 기본 옵션 정보
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
        - `armor` *string* — 방어력
        - `speed` *string* — 이동속도
        - `jump` *string* — 점프력
        - `boss_damage` *string* — 보스 몬스터 데미지 증가 (%)
        - `ignore_monster_armor` *string* — 몬스터 방어율 무시(%)
        - `all_stat` *string* — 올스탯(%)
        - `max_hp_rate` *string* — 최대 HP(%)
        - `max_mp_rate` *string* — 최대 MP(%)
        - `base_equipment_level` *integer* — 기본 착용 레벨
      - `potential_option_flag` *string* — 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
      - `additional_potential_option_flag` *string* — 에디셔널 잠재능력 개방 여부 (true 봉인, false 봉인 없음)
      - `potential_option_grade` *string* — 잠재능력 등급
      - `additional_potential_option_grade` *string* — 에디셔널 잠재능력 등급
      - `soul_potential_grade` *string* — 소울 잠재능력 등급
      - `soul_potential_amplified_grade` *integer* — 소울 증폭 단계
      - `potential_option_1` *string* — 잠재능력 첫 번째 옵션
      - `potential_option_2` *string* — 잠재능력 두 번째 옵션
      - `potential_option_3` *string* — 잠재능력 세 번째 옵션
      - `additional_potential_option_1` *string* — 에디셔널 잠재능력 첫 번째 옵션
      - `additional_potential_option_2` *string* — 에디셔널 잠재능력 두 번째 옵션
      - `additional_potential_option_3` *string* — 에디셔널 잠재능력 세 번째 옵션
      - `soul_potential_option_1` *string* — 소울 잠재능력 첫 번째 옵션
      - `soul_potential_option_2` *string* — 소울 잠재능력 두 번째 옵션
      - `soul_potential_option_3` *string* — 소울 잠재능력 세 번째 옵션
      - `equipment_level_increase` *integer* — 착용 레벨 증가
      - `item_exceptional_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemExceptionalOption* — 장비 특별 옵션 정보
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
        - `exceptional_upgrade` *integer* — 익셉셔널 강화 적용 횟수
      - `item_add_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption* — 장비 추가 옵션
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
        - `armor` *string* — 방어력
        - `speed` *string* — 이동속도
        - `jump` *string* — 점프력
        - `boss_damage` *string* — 보스 몬스터 데미지 증가 (%)
        - `damage` *string* — 데미지(%)
        - `all_stat` *string* — 올스탯(%)
        - `equipment_level_decrease` *integer* — 착용 레벨 감소
      - `growth_exp` *integer* — 성장 경험치
      - `growth_level` *integer* — 성장 레벨
      - `scroll_upgrade` *string* — 주문서 횟수
      - `cuttable_count` *string* — 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
      - `golden_hammer_flag` *string* — 황금 망치 재련 적용 (1:적용, 이외 미 적용)
      - `scroll_resilience_count` *string* — 복구 가능 횟수
      - `scroll_upgrade_able_count` *string* — 주문서 잔여 횟수
      - `soul_name` *string* — 소울 명
      - `soul_option` *string* — 소울 옵션
      - `soul_pad` *string* — 소울 공격력 증가 옵션
      - `soul_mad` *string* — 소울 마력 증가 옵션
      - `soul_active` *string* — 소울 활성 여부 (0:비활성, 1:활성)
      - `item_etc_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption* — 장비 기타 옵션 정보
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
        - `armor` *string* — 방어력
        - `speed` *string* — 이동속도
        - `jump` *string* — 점프력
      - `starforce` *string* — 강화 단계
      - `starforce_scroll_flag` *string* — 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
      - `item_starforce_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption* — 장비 스타포스 옵션 정보
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption` 과 같음)
      - `special_ring_level` *integer* — 특수 반지 레벨
      - `date_expire` *string* — 장비 유효 기간(KST)
      - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
    - `title` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectTitle* — 칭호 정보
      - `title_name` *string* — 칭호 장비 명
      - `title_icon` *string* — 칭호 아이콘
      - `title_description` *string* — 칭호 설명
      - `date_expire` *string* — 칭호 유효 기간 (KST)
      - `date_option_expire` *string* — 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST)
      - `title_shape_name` *string* — 외형 설정에 등록한 칭호 장비 명
      - `title_shape_icon` *string* — 외형 설정에 등록한 칭호 아이콘
      - `title_shape_description` *string* — 외형 설정에 등록한 칭호 설명
    - `dragon_equipment` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment[]* — 에반 드래곤 장비 정보 (에반인 경우 응답)
      - `item_equipment_part` *string* — 장비 부위 명
      - `item_equipment_slot` *string* — 장비 슬롯 위치
      - `item_name` *string* — 장비 명
      - `item_icon` *string* — 장비 아이콘
      - `item_description` *string* — 장비 설명
      - `item_shape_name` *string* — 장비 외형
      - `item_shape_icon` *string* — 장비 외형 아이콘
      - `item_gender` *string* — 전용 성별
      - `item_total_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption* — 장비 최종 옵션 정보
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemTotalOption` 과 같음)
      - `item_base_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption* — 아이템 기본 옵션 정보
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemBaseOption` 과 같음)
      - `equipment_level_increase` *integer* — 착용 레벨 증가
      - `item_exceptional_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipmentItemExceptionalOption* — 아이템 특별 옵션 정보
        - `str` *string* — STR
        - `dex` *string* — DEX
        - `int` *string* — INT
        - `luk` *string* — LUK
        - `max_hp` *string* — 최대 HP
        - `max_mp` *string* — 최대 MP
        - `attack_power` *string* — 공격력
        - `magic_power` *string* — 마력
      - `item_add_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption* — 아이템 추가 옵션
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemAddOption` 과 같음)
      - `growth_exp` *integer* — 성장 경험치
      - `growth_level` *integer* — 성장 레벨
      - `scroll_upgrade` *string* — 주문서 횟수
      - `cuttable_count` *string* — 가위 사용 가능 횟수
      - `golden_hammer_flag` *string* — 황금 망치 재련 적용
      - `scroll_resilience_count` *string* — 복구 가능 횟수
      - `scroll_upgrade_able_count` *string* — 주문서 잔여 횟수
      - `soul_name` *string* — 소울 명
      - `soul_option` *string* — 소울 옵션
      - `item_etc_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption* — 아이템 기타 옵션 정보
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption` 과 같음)
      - `starforce` *string* — 강화 단계
      - `starforce_scroll_flag` *string* — 장비 강화 주문서 사용 여부
      - `item_starforce_option` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption* — 장비 스타포스 옵션 정보
        - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectItemEquipmentItemEtcOption` 과 같음)
      - `special_ring_level` *integer* — 특수 반지 레벨
      - `date_expire` *string* — 장비 유효 기간
      - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
    - `mechanic_equipment` *BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment[]* — 메카닉 장비 정보 (메카닉인 경우 응답)
      - (구조는 위의 `BattlePracticeCharacterInfoItemObjectItemEquipmentObjectDragonEquipment` 과 같음)
  - `set_effect_object` *BattlePracticeCharacterInfoItemObjectSetEffectObject* — 적용 세트 효과 정보
    - `set_effect` *BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffect[]* — 세트 효과 정보
      - `set_name` *string* — 세트 효과 명
      - `total_set_count` *integer* — 세트 개수 (럭키 아이템 포함)
      - `set_effect_info` *BattlePracticeCharacterInfoItemObjectSetEffectObjectSetEffectSetEffectInfo[]* — 적용 중인 세트 효과 정보
        - `set_count` *integer* — 세트 효과 레벨 (장비 수)
        - `set_option` *string* — 세트 효과
- `cash_item_object` *BattlePracticeCharacterInfoCashItemObject* — 장착 캐시 장비 정보
  - `cash_item_equipment_base` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase[]* — 장착 중인 캐시 장비
    - `cash_item_equipment_part` *string* — 캐시 장비 부위 명
    - `cash_item_equipment_slot` *string* — 캐시 장비 슬롯 위치
    - `cash_item_name` *string* — 캐시 장비 명
    - `cash_item_icon` *string* — 캐시 장비 아이콘
    - `cash_item_description` *string* — 캐시 장비 설명
    - `cash_item_option` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption[]* — 캐시 장비의 옵션
      - `option_type` *string* — 옵션 타입
      - `option_value` *string* — 옵션 값
    - `date_expire` *string* — 캐시 장비 유효 기간 (KST)
    - `date_option_expire` *string* — 캐시 장비 옵션 유효 기간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `additional_cash_item_equipment_base` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase[]* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에서 장착 중인 캐시 장비
    - (구조는 위의 `BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBase` 과 같음)
  - `world_share_master_label_activate_flag` *string* — 월드 공유 마스터라벨 슬롯 활성화 여부 (0:미활성, 1:활성)
  - `world_share_master_label_base` *BattlePracticeCharacterInfoCashItemObjectWorldShareMasterLabelBase[]* — 월드 공유 마스터라벨 장착 장비
    - `cash_item_equipment_part` *string* — 캐시 장비 부위 명
    - `cash_item_equipment_slot` *string* — 캐시 장비 슬롯 위치
    - `cash_item_name` *string* — 캐시 장비 명
    - `cash_item_icon` *string* — 캐시 장비 아이콘
    - `cash_item_description` *string* — 캐시 장비 설명
    - `cash_item_option` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption[]* — 캐시 장비 옵션
      - (구조는 위의 `BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption` 과 같음)
    - `date_expire` *string* — 캐시 장비 유효 기간 (KST)
    - `date_option_expire` *string* — 캐시 장비 옵션 유효 기간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
    - `cash_item_label` *string* — 캐시 장비 라벨 정보
- `pet_object` *BattlePracticeCharacterInfoPetObject* — 장착 펫 정보
  - `pet_activate_flag` *string* — 활성화된 펫 유형 (0:캐릭터 펫, 1:월드 공유 펫)
  - `pet_1_name` *string* — 펫1 명
  - `pet_1_nickname` *string* — 펫1 닉네임
  - `pet_1_icon` *string* — 펫1 아이콘
  - `pet_1_description` *string* — 펫1 설명
  - `pet_1_equipment` *BattlePracticeCharacterInfoPetObjectPet1Equipment* — 펫1 장착 정보
    - `item_name` *string* — 아이템 명
    - `item_icon` *string* — 아이템 아이콘
    - `item_description` *string* — 아이템 설명
    - `item_option` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption[]* — 아이템의 표기상 옵션
      - (구조는 위의 `BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption` 과 같음)
    - `scroll_upgrade` *integer* — 주문서 횟수
    - `scroll_upgradable` *integer* — 주문서 잔여 횟수
    - `item_shape` *string* — 아이템 외형
    - `item_shape_icon` *string* — 아이템 외형 아이콘
    - `item_date_expire` *string* — 아이템 만료시간
  - `pet_1_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 펫1 버프 자동스킬 정보
    - `skill_1` *string* — 첫 번째 슬롯에 등록된 자동 스킬 명
    - `skill_1_icon` *string* — 첫 번째 슬롯에 등록된 자동 스킬의아이콘
    - `skill_2` *string* — 두 번째 슬롯에 등록된 자동 스킬 명
    - `skill_2_icon` *string* — 두 번째 슬롯에 등록된 자동 스킬 아이콘
  - `pet_1_pet_type` *string* — 펫1 원더 펫 종류
  - `pet_1_skill` *string[]* — 펫1 펫 보유 스킬
  - `pet_1_date_expire` *string* — 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `pet_2_name` *string* — 펫2 명
  - `pet_2_nickname` *string* — 펫2 닉네임
  - `pet_2_icon` *string* — 펫2 아이콘
  - `pet_2_description` *string* — 펫2 설명
  - `pet_2_equipment` *BattlePracticeCharacterInfoPetObjectPet1Equipment* — 펫2 장착 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1Equipment` 과 같음)
  - `pet_2_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 펫2 버프 자동스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1AutoSkill` 과 같음)
  - `pet_2_pet_type` *string* — 펫2 원더 펫 종류
  - `pet_2_skill` *string[]* — 펫2 펫 보유 스킬
  - `pet_2_date_expire` *string* — 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `pet_3_name` *string* — 펫3 명
  - `pet_3_nickname` *string* — 펫3 닉네임
  - `pet_3_icon` *string* — 펫3 아이콘
  - `pet_3_description` *string* — 펫3 설명
  - `pet_3_equipment` *BattlePracticeCharacterInfoPetObjectPet1Equipment* — 펫3 장착 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1Equipment` 과 같음)
  - `pet_3_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 펫3 버프 자동스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1AutoSkill` 과 같음)
  - `pet_3_pet_type` *string* — 펫3 원더 펫 종류
  - `pet_3_skill` *string[]* — 펫3 펫 보유 스킬
  - `pet_3_date_expire` *string* — 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `world_share_pet_1_name` *string* — 월드 공유 펫1 명
  - `world_share_pet_1_nickname` *string* — 월드 공유 펫1 닉네임
  - `world_share_pet_1_icon` *string* — 월드 공유 펫1 아이콘
  - `world_share_pet_1_description` *string* — 월드 공유 펫1 설명
  - `world_share_pet_1_pet_type` *string* — 월드 공유 펫1 원더 펫 종류
  - `world_share_pet_1_equipment` *BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment* — 월드 공유 펫1 장착 정보
    - `item_name` *string* — 아이템 명
    - `item_icon` *string* — 아이템 아이콘
    - `item_description` *string* — 아이템 설명
    - `item_option` *BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption[]* — 아이템의 표기상 옵션
      - (구조는 위의 `BattlePracticeCharacterInfoCashItemObjectCashItemEquipmentBaseCashItemOption` 과 같음)
    - `scroll_upgrade` *integer* — 주문서 횟수
    - `scroll_upgradable` *integer* — 주문서 잔여 횟수
    - `item_shape` *string* — 아이템 외형
    - `item_shape_icon` *string* — 아이템 외형 아이콘
    - `item_date_expire` *string* — 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)
  - `world_share_pet_1_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 월드 공유 펫1 버프 자동스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1AutoSkill` 과 같음)
  - `world_share_pet_1_skill` *string[]* — 월드 공유 펫1 펫 보유 스킬
  - `world_share_pet_1_date_expire` *string* — 월드 공유 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `world_share_pet_2_name` *string* — 월드 공유 펫2 명
  - `world_share_pet_2_nickname` *string* — 월드 공유 펫2 닉네임
  - `world_share_pet_2_icon` *string* — 월드 공유 펫2 아이콘
  - `world_share_pet_2_description` *string* — 월드 공유 펫2 설명
  - `world_share_pet_2_pet_type` *string* — 월드 공유 펫2 원더 펫 종류
  - `world_share_pet_2_equipment` *BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment* — 월드 공유 펫2 장착 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment` 과 같음)
  - `world_share_pet_2_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 월드 공유 펫2 버프 자동스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1AutoSkill` 과 같음)
  - `world_share_pet_2_skill` *string[]* — 월드 공유 펫2 펫 보유 스킬
  - `world_share_pet_2_date_expire` *string* — 월드 공유 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `world_share_pet_3_name` *string* — 월드 공유 펫3 명
  - `world_share_pet_3_nickname` *string* — 월드 공유 펫3 닉네임
  - `world_share_pet_3_icon` *string* — 월드 공유 펫3 아이콘
  - `world_share_pet_3_description` *string* — 월드 공유 펫3 설명
  - `world_share_pet_3_pet_type` *string* — 월드 공유 펫3 원더 펫 종류
  - `world_share_pet_3_equipment` *BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment* — 월드 공유 펫3 장착 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectWorldSharePet1Equipment` 과 같음)
  - `world_share_pet_3_auto_skill` *BattlePracticeCharacterInfoPetObjectPet1AutoSkill* — 월드 공유 펫3 버프 자동스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoPetObjectPet1AutoSkill` 과 같음)
  - `world_share_pet_3_skill` *string[]* — 월드 공유 펫3 펫 보유 스킬
  - `world_share_pet_3_date_expire` *string* — 월드 공유 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
  - `petite_luna_pet_skill` *BattlePracticeCharacterInfoPetObjectPetiteLunaPetSkill[]* — 루나 쁘띠 펫 스킬 정보
    - `skill_name` *string* — 스킬 명
    - `skill_description` *string* — 스킬 설명
    - `skill_effect` *string* — 스킬 효과 설명
    - `skill_icon` *string* — 스킬 아이콘
- `skill_object` *BattlePracticeCharacterInfoSkillObject* — 스킬 정보
  - `character_skill` *BattlePracticeCharacterInfoSkillObjectCharacterSkill[]* — 스킬 정보
    - `skill_name` *string* — 스킬 명
    - `skill_description` *string* — 스킬 설명
    - `skill_level` *integer* — 스킬 레벨
    - `skill_effect` *string* — 스킬 레벨 별 효과 설명
    - `skill_icon` *string* — 스킬 아이콘
- `link_skill_object` *BattlePracticeCharacterInfoLinkSkillObject* — 링크 스킬 정보
  - `character_link_skill` *BattlePracticeCharacterInfoSkillObjectCharacterSkill[]* — 링크 스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoSkillObjectCharacterSkill` 과 같음)
  - `character_owned_link_skill` *BattlePracticeCharacterInfoSkillObjectCharacterSkill* — 내 링크 스킬 정보
    - (구조는 위의 `BattlePracticeCharacterInfoSkillObjectCharacterSkill` 과 같음)
- `v_matrix_object` *BattlePracticeCharacterInfoVMatrixObject* — V 매트릭스 정보
  - `character_v_core_equipment` *BattlePracticeCharacterInfoVMatrixObjectCharacterVCoreEquipment[]* — V코어 정보
    - `slot_id` *string* — 슬롯 인덱스
    - `slot_level` *integer* — 슬롯 레벨
    - `v_core_name` *string* — 코어 명
    - `v_core_type` *string* — 코어 타입
    - `v_core_level` *integer* — 코어의 레벨
    - `v_core_skill_1` *string* — 코어에 해당하는 스킬 명
    - `v_core_skill_2` *string* — (강화 코어인 경우) 코어에 해당하는 두 번째 스킬 명
    - `v_core_skill_3` *string* — (강화 코어인 경우) 코어에 해당하는 세 번째 스킬 명
- `hexa_matrix_object` *BattlePracticeCharacterInfoHexaMatrixObject* — HEXA 매트릭스 정보
  - `hexa_core_object` *BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObject* — HEXA 매트릭스 코어 정보
    - `character_hexa_core_equipment` *BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipment[]* — HEXA 코어 정보
      - `hexa_core_name` *string* — 코어 명
      - `hexa_core_level` *integer* — 코어 레벨
      - `hexa_core_type` *string* — 코어 타입
      - `linked_skill` *BattlePracticeCharacterInfoHexaMatrixObjectHexaCoreObjectCharacterHexaCoreEquipmentLinkedSkill[]* — 연결된 스킬
        - `hexa_skill_id` *string* — HEXA 스킬 명
  - `hexa_matrix_stat_object` *BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObject* — HEXA 매트릭스 스탯 정보
    - `character_hexa_stat_core` *BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore[]* — HEXA 스탯 I 코어 정보
      - `slot_id` *string* — 슬롯 인덱스
      - `main_stat_name` *string* — 메인 스탯 명
      - `sub_stat_name_1` *string* — 첫 번째 서브 명
      - `sub_stat_name_2` *string* — 두 번째 서브 명
      - `main_stat_level` *number* — 메인 스탯 레벨
      - `sub_stat_level_1` *number* — 첫 번째 서브 레벨
      - `sub_stat_level_2` *number* — 두 번째 서브 레벨
      - `stat_grade` *number* — 스텟 코어 등급
    - `character_hexa_stat_core_2` *BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore[]* — HEXA 스탯 II 코어 정보
      - (구조는 위의 `BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore` 과 같음)
    - `character_hexa_stat_core_3` *BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore[]* — HEXA 스탯 III 코어 정보
      - (구조는 위의 `BattlePracticeCharacterInfoHexaMatrixObjectHexaMatrixStatObjectCharacterHexaStatCore` 과 같음)
- `ring_reserve_skill_object` *BattlePracticeCharacterInfoRingReserveSkillObject* — 예비 특수 반지 슬롯에 장착한 특수 반지 정보
  - `special_ring_reserve_name` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지
  - `special_ring_reserve_level` *integer* — 예비 특수 반지 슬롯에 장착한 특수 반지 레벨
  - `special_ring_reserve_icon` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지 아이콘
  - `special_ring_reserve_description` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지 설명
- `union_raider_object` *BattlePracticeCharacterInfoUnionRaiderObject* — 유니온 공격대 정보
  - `union_raider_stat` *string[]* — 유니온 공격대원 효과
  - `union_occupied_stat` *string[]* — 유니온 공격대 점령 효과
  - `union_state_stat` *string[]* — 적용 중인 유니온 스탯 효과
- `union_artifact_object` *BattlePracticeCharacterInfoUnionArtifactObject* — 유니온 아티팩트 정보
  - `union_artifact_effect` *BattlePracticeCharacterInfoUnionArtifactObjectUnionArtifactEffect[]* — 아티팩트 효과 정보
    - `name` *string* — 아티팩트 효과 명
    - `level` *number* — 아티팩트 효과 레벨
- `union_champion_object` *BattlePracticeCharacterInfoUnionChampionObject* — 유니온 챔피언 정보
  - `champion_badge_total_info` *BattlePracticeCharacterInfoUnionChampionObjectChampionBadgeTotalInfo[]* — 유니온 챔피언 휘장
    - `stat` *string* — 유니온 챔피언 휘장 효과
- `guild_object` *BattlePracticeCharacterInfoGuildObject* — 길드 정보
  - `guild_skill` *BattlePracticeCharacterInfoGuildObjectGuildSkill[]* — 길드 스킬 목록
    - `skill_name` *string* — 스킬 명
    - `skill_description` *string* — 스킬 설명
    - `skill_level` *number* — 스킬 레벨
    - `skill_effect` *string* — 스킬 레벨별 효과
    - `skill_icon` *string* — 스킬 아이콘
  - `guild_noblesse_skill` *BattlePracticeCharacterInfoGuildObjectGuildSkill[]* — 노블레스 스킬 목록
    - (구조는 위의 `BattlePracticeCharacterInfoGuildObjectGuildSkill` 과 같음)
