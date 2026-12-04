# 메이플스토리 캐릭터 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/character.yaml](specs/character.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/14_ko_script20261119040046.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/character.py`

## 공통 안내

- 메이플스토리 게임 데이터는 평균 15분 후 확인 가능합니다.
- 과거 데이터는 원하는 일자를 입력해 조회할 수 있으며, 전일 데이터는 다음날 오전 2시부터 확인할 수 있습니다. (12월 22일 데이터 조회 시, 22일 00시부터 23일 00시 사이 데이터가 조회 됩니다.)
- 게임 콘텐츠 변경으로 ocid가 변경될 수 있습니다. ocid 기반 서비스 갱신 시 유의해 주시길 바랍니다.
- 해당 API는 메이플스토리 한국의 데이터가 제공됩니다.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`CHARACTER_LIST`](#character_list) | `GET /maplestory/v1/character/list` | 캐릭터 목록 조회 | `CharacterList` |
| [`USER_ACHIEVEMENT`](#user_achievement) | `GET /maplestory/v1/user/achievement` | 업적 정보 조회 | `Achievement` |
| [`ID`](#id) | `GET /maplestory/v1/id` | 캐릭터 식별자(ocid) 조회 | `Character` |
| [`CHARACTER_BASIC`](#character_basic) | `GET /maplestory/v1/character/basic` | 기본 정보 조회 | `CharacterBasic` |
| [`CHARACTER_POPULARITY`](#character_popularity) | `GET /maplestory/v1/character/popularity` | 인기도 정보 조회 | `CharacterPopularity` |
| [`CHARACTER_STAT`](#character_stat) | `GET /maplestory/v1/character/stat` | 종합 능력치 정보 조회 | `CharacterStat` |
| [`CHARACTER_HYPER_STAT`](#character_hyper_stat) | `GET /maplestory/v1/character/hyper-stat` | 하이퍼스탯 정보 조회 | `CharacterHyperStat` |
| [`CHARACTER_PROPENSITY`](#character_propensity) | `GET /maplestory/v1/character/propensity` | 성향 정보 조회 | `CharacterPropensity` |
| [`CHARACTER_ABILITY`](#character_ability) | `GET /maplestory/v1/character/ability` | 어빌리티 정보 조회 | `CharacterAbility` |
| [`CHARACTER_ITEM_EQUIPMENT`](#character_item_equipment) | `GET /maplestory/v1/character/item-equipment` | 장착 장비 정보 조회 (캐시 장비 제외) | `CharacterItemEquipment` |
| [`CHARACTER_CASHITEM_EQUIPMENT`](#character_cashitem_equipment) | `GET /maplestory/v1/character/cashitem-equipment` | 장착 캐시 장비 정보 조회 | `CharacterCashItemEquipment` |
| [`CHARACTER_SYMBOL_EQUIPMENT`](#character_symbol_equipment) | `GET /maplestory/v1/character/symbol-equipment` | 장착 심볼 정보 조회 | `CharacterSymbolEquipment` |
| [`CHARACTER_SET_EFFECT`](#character_set_effect) | `GET /maplestory/v1/character/set-effect` | 적용 세트 효과 정보 조회 | `CharacterSetEffect` |
| [`CHARACTER_BEAUTY_EQUIPMENT`](#character_beauty_equipment) | `GET /maplestory/v1/character/beauty-equipment` | 장착 헤어, 성형, 피부 정보 조회 | `CharacterBeautyEquipment` |
| [`CHARACTER_ANDROID_EQUIPMENT`](#character_android_equipment) | `GET /maplestory/v1/character/android-equipment` | 장착 안드로이드 정보 조회 | `CharacterAndroidEquipment` |
| [`CHARACTER_PET_EQUIPMENT`](#character_pet_equipment) | `GET /maplestory/v1/character/pet-equipment` | 장착 펫 정보 조회 | `CharacterPetEquipment` |
| [`CHARACTER_SKILL`](#character_skill) | `GET /maplestory/v1/character/skill` | 스킬 정보 조회 | `CharacterSkill` |
| [`CHARACTER_LINK_SKILL`](#character_link_skill) | `GET /maplestory/v1/character/link-skill` | 장착 링크 스킬 정보 조회 | `CharacterLinkSkill` |
| [`CHARACTER_VMATRIX`](#character_vmatrix) | `GET /maplestory/v1/character/vmatrix` | V매트릭스 정보 조회 | `CharacterVMatrix` |
| [`CHARACTER_HEXAMATRIX`](#character_hexamatrix) | `GET /maplestory/v1/character/hexamatrix` | HEXA 코어 정보 조회 | `CharacterHexaMatrix` |
| [`CHARACTER_HEXAMATRIX_STAT`](#character_hexamatrix_stat) | `GET /maplestory/v1/character/hexamatrix-stat` | HEXA 매트릭스 설정 HEXA 스탯 정보 조회 | `CharacterHexaMatrixStat` |
| [`CHARACTER_DOJANG`](#character_dojang) | `GET /maplestory/v1/character/dojang` | 무릉도장 최고 기록 정보 조회 | `CharacterDojang` |
| [`CHARACTER_OTHER_STAT`](#character_other_stat) | `GET /maplestory/v1/character/other-stat` | 기타 능력치 영향 요소 정보 조회 | `CharacterOtherStat` |
| [`CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT`](#character_ring_exchange_skill_equipment) | `GET /maplestory/v1/character/ring-exchange-skill-equipment` | 링 익스체인지 스킬 등록 장비 조회 | `RingExchangeSkillEquipment` |
| [`CHARACTER_RING_RESERVE_SKILL_EQUIPMENT`](#character_ring_reserve_skill_equipment) | `GET /maplestory/v1/character/ring-reserve-skill-equipment` | 예비 특수 반지 장착 정보 조회 | `RingReserveSkillEquipment` |

<a id="character_list"></a>
## 캐릭터 목록 조회 — `CHARACTER_LIST`

`GET https://open.api.nexon.com/maplestory/v1/character/list` · 응답: `schemas.character.CharacterList`

계정의 보유 캐릭터 목록을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_LIST, api_key)  # → schemas.character.CharacterList
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/list"
```

### 응답 필드 (`CharacterList`)

- `account_list` *CharacterListAccountList[]* — 메이플스토리 계정 목록
  - `account_id` *string* — 메이플스토리 계정 식별자
  - `character_list` *CharacterListAccountListCharacterList[]* — 캐릭터 목록
    - `ocid` *string* — 캐릭터 식별자
    - `character_name` *string* — 캐릭터 명
    - `world_name` *string* — 월드 명
    - `character_class` *string* — 캐릭터 직업
    - `character_level` *integer* — 캐릭터 레벨

<a id="user_achievement"></a>
## 업적 정보 조회 — `USER_ACHIEVEMENT`

`GET https://open.api.nexon.com/maplestory/v1/user/achievement` · 응답: `schemas.character.Achievement`

계정의 업적 정보를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.USER_ACHIEVEMENT, api_key)  # → schemas.character.Achievement
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/user/achievement"
```

### 응답 필드 (`Achievement`)

- `account_list` *AchievementAccountList[]* — 메이플스토리 계정 목록
  - `account_id` *string* — 메이플스토리 계정 식별자
  - `achievement_achieve` *AchievementAccountListAchievementAchieve[]* — 달성 업적 정보
    - `achievement_name` *string* — 업적 명
    - `achievement_description` *string* — 업적 설명

<a id="id"></a>
## 캐릭터 식별자(ocid) 조회 — `ID`

`GET https://open.api.nexon.com/maplestory/v1/id` · 응답: `schemas.character.Character`

캐릭터 식별자(ocid)를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `character_name` | `character_name` | query | O | 캐릭터 명 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.ID, api_key, character_name='캐릭터명')  # → schemas.character.Character
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/id?character_name=캐릭터명"
```

### 응답 필드 (`Character`)

- `ocid` *string* — 캐릭터 식별자

<a id="character_basic"></a>
## 기본 정보 조회 — `CHARACTER_BASIC`

`GET https://open.api.nexon.com/maplestory/v1/character/basic` · 응답: `schemas.character.CharacterBasic`

기본 정보를 조회합니다.
<br>2023년 12월 21일 데이터부터 조회할 수 있습니다.
- 조회된 캐릭터 외형 이미지 URL에 쿼리 파리미터를 사용하여 캐릭터 이미지의 동작이나 감정표현을 변경하실 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid='<ocid>')  # → schemas.character.CharacterBasic
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/basic?ocid=<ocid>"
```

### 응답 필드 (`CharacterBasic`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_name` *string* — 캐릭터 명
- `world_name` *string* — 월드 명
- `character_gender` *string* — 캐릭터 성별
- `character_class` *string* — 캐릭터 직업
- `character_class_level` *string* — 캐릭터 전직 차수
- `character_level` *integer* — 캐릭터 레벨
- `character_exp` *integer* — 현재 레벨에서 보유한 경험치
- `character_exp_rate` *string* — 현재 레벨에서 경험치 퍼센트
- `character_guild_name` *string* — 캐릭터 소속 길드 명
- `character_image` *string* — 캐릭터 외형 이미지
  - ※ 이벤트 캐릭터인 사이타마의 경우 기본 모션만 제공되며, 쿼리 파라미터를 통한 모습 변경이 불가합니다.
  - 이펙트형 장비를 장착한 경우, 이펙트를 제외한 외형만 아바타 이미지에 적용됩니다.
  - 조회된 캐릭터 외형 이미지 URL에 쿼리 파리미터를 사용하여 캐릭터 이미지의 동작이나 감정표현을 변경하실 수 있습니다.
  - 쿼리 파라미터는 API로 조회된 URL 뒤에 물음표(?)와 "Key=value" 쌍을 입력하여 조회합니다.
  - 여러 개의 쿼리 파라미터를 전달하려면 파라미터 사이에 앰퍼샌드(&)을 추가하여 하나의 문자열로 입력합니다.
  - 액션 및 감정표현에 프레임 값("Key=value.number")을 입력하여 아바타 이미지를 프레임 별로 조회 가능합니다. (20250116 추가)
  - 게임에 설정된 무기 모션이 반영된 이미지로 조회되며, 무기 모션 파라미터로 변경하며 사용할 수 있습니다. (20251120 추가)
  - 예시: https://open.api.nexon.com/static/maplestory/character/look/ABCDEFG**?action=A00.2&emotion=E00**
  - 캐릭터 외형 이미지에 사용할 수 있는 쿼리 파라미터는 다음과 같습니다.
  - action: 액션 (A00 ~ A41)
  - A00: stand1 (default)<br> - frame: 0 ~ 2
  - A01: stand2<br> - frame: 0 ~ 2
  - A02: walk1<br> - frame: 0 ~ 3
  - A03: walk2<br> - frame: 0 ~ 3
  - A04: prone<br> - frame: 0
  - A05: fly<br> - frame: 0 ~ 1
  - A06: jump<br> - frame: 0
  - A07: sit<br> - frame: 0
  - A08: ladder<br> - frame: 0 ~ 1
  - A09: rope<br> - frame: 0 ~ 1
  - A10: heal<br> - frame: 0 ~ 2
  - A11: alert<br> - frame: 0 ~ 2
  - A12: proneStab<br> - frame: 0 ~ 1
  - A13: swingO1<br> - frame: 0 ~ 2
  - A14: swingO2<br> - frame: 0 ~ 2
  - A15: swingO3<br> - frame: 0 ~ 2
  - A16: swingOF<br> - frame: 0 ~ 3
  - A17: swingP1<br> - frame: 0 ~ 2
  - A18: swingP2<br> - frame: 0 ~ 2
  - A19: swingPF<br> - frame: 0 ~ 3
  - A20: swingT1<br> - frame: 0 ~ 2
  - A21: swingT2<br> - frame: 0 ~ 2
  - A22: swingT3<br> - frame: 0 ~ 2
  - A23: swingTF<br> - frame: 0 ~ 3
  - A24: stabO1<br> - frame: 0 ~ 1
  - A25: stabO2<br> - frame: 0 ~ 1
  - A26: stabOF<br> - frame: 0 ~ 2
  - A27: stabT1<br> - frame: 0 ~ 2
  - A28: stabT2<br> - frame: 0 ~ 2
  - A29: stabTF<br> - frame: 0 ~ 3
  - A30: shoot1<br> - frame: 0 ~ 2
  - A31: shoot2<br> - frame: 0 ~ 4
  - A32: shootF<br> - frame: 0 ~ 2
  - A33: dead<br> - frame: 0
  - A34: ghostwalk<br> - frame: 0 ~ 3
  - A35: ghoststand<br> - frame: 0 ~ 2
  - A36: ghostjump<br> - frame: 0
  - A37: ghostproneStab<br> - frame: 0 ~ 1
  - A38: ghostladder<br> - frame: 0 ~ 1
  - A39: ghostrope<br> - frame: 0 ~ 1
  - A40: ghostfly<br> - frame: 0 ~ 1
  - A41: ghostsit<br> - frame: 0 ~ 0
  - emotion: 감정표현 (E00 ~ E24)
  - E00: default (default)<br> - frame: 0
  - E01: wink<br> - frame: 0
  - E02: smile<br> - frame: 0
  - E03: cry<br> - frame: 0
  - E04: angry<br> - frame: 0
  - E05: bewildered<br> - frame: 0
  - E06: blink<br> - frame: 0 ~ 2
  - E07: blaze<br> - frame: 0 ~ 1
  - E08: bowing<br> - frame: 0 ~ 1
  - E09: cheers<br> - frame: 0
  - E10: chu<br> - frame: 0
  - E11: dam<br> - frame: 0 ~ 1
  - E12: despair<br> - frame: 0 ~ 1
  - E13: glitter<br> - frame: 0 ~ 1
  - E14: hit<br> - frame: 0
  - E15: hot<br> - frame: 0 ~ 1
  - E16: hum<br> - frame: 0 ~ 1
  - E17: love<br> - frame: 0 ~ 1
  - E18: oops<br> - frame: 0
  - E19: pain<br> - frame: 0
  - E20: troubled<br> - frame: 0
  - E21: qBlue<br> - frame: 0
  - E22: shine<br> - frame: 0
  - E23: stunned<br> - frame: 0
  - E24: vomit<br> - frame: 0 ~ 1
  - wmotion: 무기 모션 (W00 ~ W04)
  - W00: 기본 모션 (default, 무기 타입에 따른 모션)
  - W01: 한손 모션
  - W02: 두손 모션
  - W03: 건 모션
  - W04: 무기 제외
- `character_date_create` *string* — 캐릭터 생성일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `access_flag` *string* — 최근 7일간 접속 여부 (true 접속, false 미접속)
- `liberation_quest_clear` *string* — 해방 퀘스트 완료 여부 (0:미완료, 1:제네시스 무기 해방, 2:데스티니 무기 1차 해방, 3:데스티니 무기 2차 초월)

<a id="character_popularity"></a>
## 인기도 정보 조회 — `CHARACTER_POPULARITY`

`GET https://open.api.nexon.com/maplestory/v1/character/popularity` · 응답: `schemas.character.CharacterPopularity`

인기도 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_POPULARITY, api_key, ocid='<ocid>')  # → schemas.character.CharacterPopularity
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/popularity?ocid=<ocid>"
```

### 응답 필드 (`CharacterPopularity`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `popularity` *integer* — 캐릭터 인기도

<a id="character_stat"></a>
## 종합 능력치 정보 조회 — `CHARACTER_STAT`

`GET https://open.api.nexon.com/maplestory/v1/character/stat` · 응답: `schemas.character.CharacterStat`

종합 능력치 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_STAT, api_key, ocid='<ocid>')  # → schemas.character.CharacterStat
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/stat?ocid=<ocid>"
```

### 응답 필드 (`CharacterStat`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `final_stat` *CharacterStatFinalStat[]* — 현재 스탯 정보
  - `stat_name` *string* — 스탯 명 (예: `최소 스탯 공격력`)
  - `stat_value` *string* — 스탯 값 (예: `43.75`)
- `remain_ap` *integer* — 잔여 AP

<a id="character_hyper_stat"></a>
## 하이퍼스탯 정보 조회 — `CHARACTER_HYPER_STAT`

`GET https://open.api.nexon.com/maplestory/v1/character/hyper-stat` · 응답: `schemas.character.CharacterHyperStat`

하이퍼스탯 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_HYPER_STAT, api_key, ocid='<ocid>')  # → schemas.character.CharacterHyperStat
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/hyper-stat?ocid=<ocid>"
```

### 응답 필드 (`CharacterHyperStat`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `use_preset_no` *string* — 적용 중인 프리셋 번호
- `use_available_hyper_stat` *integer* — 사용 가능한 최대 하이퍼스탯 포인트
- `hyper_stat_preset_1` *CharacterHyperStatHyperStatPreset1[]* — 1번 프리셋 하이퍼 스탯 정보
  - `stat_type` *string* — 스탯 종류
  - `stat_point` *integer* — 스탯 투자 포인트
  - `stat_level` *integer* — 스탯 레벨
  - `stat_increase` *string* — 스탯 상승량
- `hyper_stat_preset_1_remain_point` *integer* — 1번 프리셋 하이퍼 스탯 잔여 포인트
- `hyper_stat_preset_2` *CharacterHyperStatHyperStatPreset1[]* — 2번 프리셋 하이퍼 스탯 정보
  - (구조는 위의 `CharacterHyperStatHyperStatPreset1` 과 같음)
- `hyper_stat_preset_2_remain_point` *integer* — 2번 프리셋 하이퍼 스탯 잔여 포인트
- `hyper_stat_preset_3` *CharacterHyperStatHyperStatPreset1[]* — 3번 프리셋 하이퍼 스탯 정보
  - (구조는 위의 `CharacterHyperStatHyperStatPreset1` 과 같음)
- `hyper_stat_preset_3_remain_point` *integer* — 3번 프리셋 하이퍼 스탯 잔여 포인트

<a id="character_propensity"></a>
## 성향 정보 조회 — `CHARACTER_PROPENSITY`

`GET https://open.api.nexon.com/maplestory/v1/character/propensity` · 응답: `schemas.character.CharacterPropensity`

성향 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_PROPENSITY, api_key, ocid='<ocid>')  # → schemas.character.CharacterPropensity
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/propensity?ocid=<ocid>"
```

### 응답 필드 (`CharacterPropensity`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `charisma_level` *integer* — 카리스마 레벨
- `sensibility_level` *integer* — 감성 레벨
- `insight_level` *integer* — 통찰력 레벨
- `willingness_level` *integer* — 의지 레벨
- `handicraft_level` *integer* — 손재주 레벨
- `charm_level` *integer* — 매력 레벨

<a id="character_ability"></a>
## 어빌리티 정보 조회 — `CHARACTER_ABILITY`

`GET https://open.api.nexon.com/maplestory/v1/character/ability` · 응답: `schemas.character.CharacterAbility`

어빌리티 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_ABILITY, api_key, ocid='<ocid>')  # → schemas.character.CharacterAbility
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/ability?ocid=<ocid>"
```

### 응답 필드 (`CharacterAbility`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `ability_grade` *string* — 어빌리티 등급
- `ability_info` *CharacterAbilityAbilityInfo[]* — 어빌리티 정보
  - `ability_no` *string* — 어빌리티 번호
  - `ability_grade` *string* — 어빌리티 등급
  - `ability_value` *string* — 어빌리티 옵션 및 수치
- `remain_fame` *integer* — 보유 명성치
- `preset_no` *integer* — 적용 중인 어빌리티 프리셋 번호(number)
- `ability_preset_1` *CharacterAbilityAbilityPreset1* — 어빌리티 1번 프리셋 전체 정보
  - `ability_preset_grade` *string* — 어빌리티 1번 프리셋의 어빌리티 등급
  - `ability_info` *CharacterAbilityAbilityInfo[]* — 어빌리티 1번 프리셋 정보
    - (구조는 위의 `CharacterAbilityAbilityInfo` 과 같음)
- `ability_preset_2` *CharacterAbilityAbilityPreset1* — 어빌리티 2번 프리셋 전체 정보
  - (구조는 위의 `CharacterAbilityAbilityPreset1` 과 같음)
- `ability_preset_3` *CharacterAbilityAbilityPreset1* — 어빌리티 3번 프리셋 전체 정보
  - (구조는 위의 `CharacterAbilityAbilityPreset1` 과 같음)

<a id="character_item_equipment"></a>
## 장착 장비 정보 조회 (캐시 장비 제외) — `CHARACTER_ITEM_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/item-equipment` · 응답: `schemas.character.CharacterItemEquipment`

장착한 장비 중 캐시 장비를 제외한 나머지 장비 정보를 조회합니다.
<br>2023년 12월 21일 데이터부터 조회할 수 있습니다.
<br>훈장 외형, 칭호 외형 정보는 2025년 1월 16일 메이플스토리 점검 이후 데이터부터 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_ITEM_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterItemEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/item-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterItemEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_gender` *string* — 캐릭터 성별
- `character_class` *string* — 캐릭터 직업
- `preset_no` *integer* — 적용 중인 장비 프리셋 번호(number)
- `item_equipment` *CharacterItemEquipmentItemEquipment[]* — 장비 정보
  - `item_equipment_part` *string* — 장비 부위 명
  - `item_equipment_slot` *string* — 장비 슬롯 위치
  - `item_name` *string* — 장비 명
  - `item_icon` *string* — 장비 아이콘
  - `item_description` *string* — 장비 설명
  - `item_shape_name` *string* — 장비 외형
  - `item_shape_icon` *string* — 장비 외형 아이콘
  - `item_gender` *string* — 전용 성별
  - `item_total_option` *CharacterItemEquipmentItemEquipmentItemTotalOption* — 장비 최종 옵션 정보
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
    - `boss_damage` *string* — 보스 몬스터 데미지 증가(%)
    - `ignore_monster_armor` *string* — 몬스터 방어율 무시(%)
    - `all_stat` *string* — 올스탯(%)
    - `damage` *string* — 데미지(%)
    - `equipment_level_decrease` *integer* — 착용 레벨 감소
    - `max_hp_rate` *string* — 최대 HP(%)
    - `max_mp_rate` *string* — 최대 MP(%)
  - `item_base_option` *CharacterItemEquipmentItemEquipmentItemBaseOption* — 장비 기본 옵션 정보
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
    - `boss_damage` *string* — 보스 몬스터 데미지 증가(%)
    - `ignore_monster_armor` *string* — 몬스터 방어율 무시(%)
    - `all_stat` *string* — 올스탯(%)
    - `max_hp_rate` *string* — 최대 HP(%)
    - `max_mp_rate` *string* — 최대 MP(%)
    - `base_equipment_level` *integer* — 기본 착용 레벨
  - `potential_option_flag` *string* — 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
  - `additional_potential_option_flag` *string* — 에디셔널 잠재능력 봉인 여부 (true 봉인, false 봉인 없음)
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
  - `item_exceptional_option` *CharacterItemEquipmentItemEquipmentItemExceptionalOption* — 장비 특별 옵션 정보
    - `str` *string* — STR
    - `dex` *string* — DEX
    - `int` *string* — INT
    - `luk` *string* — LUK
    - `max_hp` *string* — 최대 HP
    - `max_mp` *string* — 최대 MP
    - `attack_power` *string* — 공격력
    - `magic_power` *string* — 마력
    - `exceptional_upgrade` *integer* — 익셉셔널 강화 적용 횟수
  - `item_add_option` *CharacterItemEquipmentItemEquipmentItemAddOption* — 장비 추가 옵션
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
    - `boss_damage` *string* — 보스 몬스터 데미지 증가(%)
    - `damage` *string* — 데미지(%)
    - `all_stat` *string* — 올스탯(%)
    - `equipment_level_decrease` *integer* — 착용 레벨 감소
  - `growth_exp` *integer* — 성장 경험치
  - `growth_level` *integer* — 성장 레벨
  - `scroll_upgrade` *string* — 주문서 횟수
  - `cuttable_count` *string* — 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
  - `golden_hammer_flag` *string* — 황금 망치 재련 적용 (1:적용, 이외 미 적용)
  - `scroll_resilience_count` *string* — 복구 가능 횟수
  - `scroll_upgradable_count` *string* — 주문서 잔여 횟수
  - `soul_name` *string* — 소울 명
  - `soul_option` *string* — 소울 옵션
  - `soul_pad` *string* — 소울 공격력 증가 옵션
  - `soul_mad` *string* — 소울 마력 증가 옵션
  - `soul_active` *string* — 소울 활성 여부 (0:비활성, 1:활성)
  - `item_etc_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 기타 옵션 정보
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
  - `item_starforce_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 스타포스 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemEtcOption` 과 같음)
  - `special_ring_level` *integer* — 특수 반지 레벨
  - `date_expire` *string* — 장비 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `item_equipment_preset_1` *CharacterItemEquipmentItemEquipmentPreset1[]* — 1번 프리셋 장비 정보
  - `item_equipment_part` *string* — 장비 부위 명
  - `equipment_slot` *string* — 장비 슬롯 위치
  - `item_name` *string* — 장비 명
  - `item_icon` *string* — 장비 아이콘
  - `item_description` *string* — 장비 설명
  - `item_shape_name` *string* — 장비 외형
  - `item_shape_icon` *string* — 장비 외형 아이콘
  - `item_gender` *string* — 전용 성별
  - `item_total_option` *CharacterItemEquipmentItemEquipmentItemTotalOption* — 장비 최종 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemTotalOption` 과 같음)
  - `item_base_option` *CharacterItemEquipmentItemEquipmentItemBaseOption* — 장비 기본 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemBaseOption` 과 같음)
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
  - `item_exceptional_option` *CharacterItemEquipmentItemEquipmentItemExceptionalOption* — 장비 특별 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemExceptionalOption` 과 같음)
  - `item_add_option` *CharacterItemEquipmentItemEquipmentItemAddOption* — 장비 추가 옵션
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemAddOption` 과 같음)
  - `growth_exp` *integer* — 성장 경험치
  - `growth_level` *integer* — 성장 레벨
  - `scroll_upgrade` *string* — 주문서 횟수
  - `cuttable_count` *string* — 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
  - `golden_hammer_flag` *string* — 황금 망치 재련 적용 (1:적용, 이외 미 적용)
  - `scroll_resilience_count` *string* — 복구 가능 횟수
  - `scroll_upgradable_count` *string* — 주문서 잔여 횟수
  - `soul_name` *string* — 소울 명
  - `soul_option` *string* — 소울 옵션
  - `soul_pad` *string* — 소울 공격력 증가 옵션
  - `soul_mad` *string* — 소울 마력 증가 옵션
  - `soul_active` *string* — 소울 활성 여부 (0:비활성, 1:활성)
  - `item_etc_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 기타 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemEtcOption` 과 같음)
  - `starforce` *string* — 강화 단계
  - `starforce_scroll_flag` *string* — 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
  - `item_starforce_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 스타포스 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemEtcOption` 과 같음)
  - `special_ring_level` *integer* — 특수 반지 레벨
  - `date_expire` *string* — 장비 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `item_equipment_preset_2` *CharacterItemEquipmentItemEquipmentPreset1[]* — 2번 프리셋 장비 정보
  - (구조는 위의 `CharacterItemEquipmentItemEquipmentPreset1` 과 같음)
- `item_equipment_preset_3` *CharacterItemEquipmentItemEquipmentPreset1[]* — 3번 프리셋 장비 정보
  - (구조는 위의 `CharacterItemEquipmentItemEquipmentPreset1` 과 같음)
- `title` *CharacterItemEquipmentTitle* — 칭호 정보
  - `preset_no` *integer* — 적용 중인 프리셋 번호
  - `title_name` *string* — 칭호 장비 명
  - `title_icon` *string* — 칭호 아이콘
  - `title_description` *string* — 칭호 설명
  - `date_expire` *string* — 칭호 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `date_option_expire` *string* — 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `title_shape_name` *string* — 외형 설정에 등록한 칭호 장비 명
  - `title_shape_icon` *string* — 외형 설정에 등록한 칭호 아이콘
  - `title_shape_description` *string* — 외형 설정에 등록한 칭호 설명
  - `title_preset_1` *CharacterItemEquipmentTitleTitlePreset1* — 프리셋 1번 칭호 정보
    - `title_name` *string* — 칭호 장비 명
    - `title_icon` *string* — 칭호 아이콘
    - `title_description` *string* — 칭호 설명
    - `date_expire` *string* — 칭호 유효 기간 (KST)
    - `date_option_expire` *string* — 칭호 옵션 유효 기간 (expired:만료, null:무제한) (KST)
    - `title_shape_name` *string* — 외형 설정에 등록한 칭호 장비 명
    - `title_shape_icon` *string* — 외형 설정에 등록한 칭호 아이콘
    - `title_shape_description` *string* — 외형 설정에 등록한 칭호 설명
    - `disable_flag` *string* — 비활성화 여부
  - `title_preset_2` *CharacterItemEquipmentTitleTitlePreset1* — 프리셋 2번 칭호 정보
    - (구조는 위의 `CharacterItemEquipmentTitleTitlePreset1` 과 같음)
  - `title_preset_3` *CharacterItemEquipmentTitleTitlePreset1* — 프리셋 3번 칭호 정보
    - (구조는 위의 `CharacterItemEquipmentTitleTitlePreset1` 과 같음)
- `medal_shape` *CharacterItemEquipmentMedalShape* — 외형 설정에 등록한 훈장 외형 정보
  - `medal_shape_name` *string* — 외형 설정에 등록한 훈장 장비 명
  - `medal_shape_icon` *string* — 외형 설정에 등록한 훈장 아이콘
  - `medal_shape_description` *string* — 외형 설정에 등록한 훈장 설명
  - `medal_shape_changed_name` *string* — 외형 설정에 등록한 훈장의 모루 적용 장비 명
  - `medal_shape_changed_icon` *string* — 외형 설정에 등록한 훈장의 모루 적용 아이콘
  - `medal_shape_changed_description` *string* — 외형 설정에 등록한 훈장의 모루 적용 훈장 설명
- `dragon_equipment` *CharacterItemEquipmentDragonEquipment[]* — 에반 드래곤 장비 정보 (에반인 경우 응답)
  - `item_equipment_part` *string* — 장비 부위 명
  - `equipment_slot` *string* — 장비 슬롯 위치
  - `item_name` *string* — 장비 명
  - `item_icon` *string* — 장비 아이콘
  - `item_description` *string* — 장비 설명
  - `item_shape_name` *string* — 장비 외형
  - `item_shape_icon` *string* — 장비 외형 아이콘
  - `item_gender` *string* — 전용 성별
  - `item_total_option` *CharacterItemEquipmentItemEquipmentItemTotalOption* — 장비 최종 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemTotalOption` 과 같음)
  - `item_base_option` *CharacterItemEquipmentItemEquipmentItemBaseOption* — 장비 기본 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemBaseOption` 과 같음)
  - `equipment_level_increase` *integer* — 착용 레벨 증가
  - `item_exceptional_option` *CharacterItemEquipmentDragonEquipmentItemExceptionalOption* — 장비 특별 옵션 정보
    - `str` *string* — STR
    - `dex` *string* — DEX
    - `int` *string* — INT
    - `luk` *string* — LUK
    - `max_hp` *string* — 최대 HP
    - `max_mp` *string* — 최대 MP
    - `attack_power` *string* — 공격력
    - `magic_power` *string* — 마력
  - `item_add_option` *CharacterItemEquipmentItemEquipmentItemAddOption* — 장비 추가 옵션
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemAddOption` 과 같음)
  - `growth_exp` *integer* — 성장 경험치
  - `growth_level` *integer* — 성장 레벨
  - `scroll_upgrade` *string* — 주문서 횟수
  - `cuttable_count` *string* — 가위 사용 가능 횟수 (교환 불가 장비, 가위 횟수가 없는 교환 가능 장비는 255)
  - `golden_hammer_flag` *string* — 황금 망치 재련 적용 (1:적용, 이외 미 적용)
  - `scroll_resilience_count` *string* — 복구 가능 횟수
  - `scroll_upgradable_count` *string* — 주문서 잔여 횟수
  - `soul_name` *string* — 소울 명
  - `soul_option` *string* — 소울 옵션
  - `item_etc_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 기타 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemEtcOption` 과 같음)
  - `starforce` *string* — 강화 단계
  - `starforce_scroll_flag` *string* — 놀라운 장비 강화 주문서 사용 여부 (0:미사용, 1:사용)
  - `item_starforce_option` *CharacterItemEquipmentItemEquipmentItemEtcOption* — 장비 스타포스 옵션 정보
    - (구조는 위의 `CharacterItemEquipmentItemEquipmentItemEtcOption` 과 같음)
  - `special_ring_level` *integer* — 특수 반지 레벨
  - `date_expire` *string* — 장비 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `mechanic_equipment` *CharacterItemEquipmentDragonEquipment[]* — 메카닉 장비 정보 (메카닉인 경우 응답)
  - (구조는 위의 `CharacterItemEquipmentDragonEquipment` 과 같음)

<a id="character_cashitem_equipment"></a>
## 장착 캐시 장비 정보 조회 — `CHARACTER_CASHITEM_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/cashitem-equipment` · 응답: `schemas.character.CharacterCashItemEquipment`

장착한 캐시 장비 정보를 조회합니다.
<br>2023년 12월 21일 데이터부터 조회할 수 있습니다.
<br>장착 중인 캐시 장비의 스킬 정보는 2025년 1월 16일 메이플스토리 점검 이후 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_CASHITEM_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterCashItemEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/cashitem-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterCashItemEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_gender` *string* — 캐릭터 성별
- `character_class` *string* — 캐릭터 직업
- `character_look_mode` *string* — 캐릭터 외형 모드(0:일반 모드, 1:제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드)
- `world_share_master_label_activate_flag` *string* — 월드 공유 마스터라벨 슬롯 활성화 여부 (0:비활성, 1:활성)
- `preset_no` *integer* — 적용 중인 캐시 장비 프리셋 번호
- `cash_item_equipment_base` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 장착 중인 캐시 장비
  - `cash_item_equipment_part` *string* — 캐시 장비 부위 명
  - `cash_item_equipment_slot` *string* — 캐시 장비 슬롯 위치
  - `cash_item_name` *string* — 캐시 장비 명
  - `cash_item_icon` *string* — 캐시 장비 아이콘
  - `cash_item_description` *string* — 캐시 장비 설명
  - `cash_item_option` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption[]* — 캐시 장비 옵션
    - `option_type` *string* — 옵션 타입
    - `option_value` *string* — 옵션 값
  - `date_expire` *string* — 캐시 장비 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `date_option_expire` *string* — 캐시 장비 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
  - `cash_item_label` *string* — 캐시 장비 라벨 정보
  - `coloring_prism_flag` *string* — 컬러링 프리즘 적용 여부(0:미적용, 1:적용)
  - `cash_item_coloring_prism` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism* — 캐시 장비 컬러링 프리즘 정보
    - `color_range` *string* — 컬러링 프리즘 색상 범위
    - `hue` *integer* — 컬러링 프리즘 색조
    - `saturation` *integer* — 컬러링 프리즘 채도
    - `value` *integer* — 컬러링 프리즘 명도
    - `black_inclusive_flag` *string* — 순수한 검은색도 명도 조절에 포함 여부 (0:미포함, 1:포함)
  - `effect_prism_flag` *string* — 이펙트 프리즘 적용 여부(0:미적용, 1:적용)
  - `cash_item_effect_prism` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism* — 캐시 장비(무기) 이펙트 프리즘 정보<br>2025년 11월 20일 데이터부터 조회할 수 있습니다.
    - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism` 과 같음)
  - `item_gender` *string* — 아이템 장착 가능 성별
  - `skills` *string[]* — 스킬명
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
  - `emotion_name` *string* — 표정 합성 정보<br>2025년 11월 20일 데이터부터 조회할 수 있습니다.
  - `custom_origin` *CharacterCashItemEquipmentCashItemEquipmentBaseCustomOrigin[]* — 커스텀 오리진 정보
    - `custom_origin_no` *integer* — 커스텀 오리진 번호
    - `x` *string* — x축 위치
    - `y` *string* — y축 위치
- `cash_item_equipment_preset_1` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 1번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `cash_item_equipment_preset_2` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 2번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `cash_item_equipment_preset_3` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 3번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `additional_cash_item_equipment_base` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에서 장착 중인 캐시 장비
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `additional_cash_item_equipment_preset_1` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 1번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `additional_cash_item_equipment_preset_2` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 2번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `additional_cash_item_equipment_preset_3` *CharacterCashItemEquipmentCashItemEquipmentBase[]* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드의 3번 코디 프리셋
  - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBase` 과 같음)
- `world_share_master_label_base` *CharacterCashItemEquipmentWorldShareMasterLabelBase[]* — 월드 공유 마스터라벨 장착 장비
  - `cash_item_equipment_part` *string* — 캐시 장비 부위 명
  - `cash_item_equipment_slot` *string* — 캐시 장비 슬롯 위치
  - `cash_item_name` *string* — 캐시 장비 명
  - `cash_item_icon` *string* — 캐시 장비 아이콘
  - `cash_item_description` *string* — 캐시 장비 설명
  - `cash_item_option` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption[]* — 캐시 장비의 옵션
    - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption` 과 같음)
  - `date_expire` *string* — 캐시 장비 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `date_option_expire` *string* — 캐시 장비 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
  - `cash_item_label` *string* — 캐시 장비 라벨 정보
  - `coloring_prism_flag` *string* — 컬러링 프리즘 적용 여부(0:미적용, 1:적용)
  - `cash_item_coloring_prism` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism* — 캐시 장비 컬러링 프리즘 정보
    - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism` 과 같음)
  - `effect_prism_flag` *string* — 이펙트 프리즘 적용 여부(0:미적용, 1:적용)
  - `cash_item_effect_prism` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism* — 캐시 장비(무기) 이펙트 프리즘 정보<br>2025년 11월 20일 데이터부터 조회할 수 있습니다.
    - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBaseCashItemColoringPrism` 과 같음)
  - `item_gender` *string* — 아이템 장착 가능 성별
  - `skills` *string[]* — 스킬명
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)

<a id="character_symbol_equipment"></a>
## 장착 심볼 정보 조회 — `CHARACTER_SYMBOL_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/symbol-equipment` · 응답: `schemas.character.CharacterSymbolEquipment`

장착한 심볼 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_SYMBOL_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterSymbolEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/symbol-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterSymbolEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `symbol` *CharacterSymbolEquipmentSymbol[]* — 심볼 정보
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

<a id="character_set_effect"></a>
## 적용 세트 효과 정보 조회 — `CHARACTER_SET_EFFECT`

`GET https://open.api.nexon.com/maplestory/v1/character/set-effect` · 응답: `schemas.character.CharacterSetEffect`

적용받고 있는 세트 효과 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_SET_EFFECT, api_key, ocid='<ocid>')  # → schemas.character.CharacterSetEffect
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/set-effect?ocid=<ocid>"
```

### 응답 필드 (`CharacterSetEffect`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `set_effect` *CharacterSetEffectSetEffect[]* — 세트 효과 정보
  - `set_name` *string* — 세트 효과 명
  - `total_set_count` *integer* — 세트 개수 (럭키 아이템 포함)
  - `set_effect_info` *CharacterSetEffectSetEffectSetEffectInfo[]* — 적용 중인 세트 효과 정보
    - `set_count` *integer* — 세트 효과 레벨 (장비 수)
    - `set_option` *string* — 세트 효과
  - `set_option_full` *CharacterSetEffectSetEffectSetEffectInfo[]* — 모든 세트 효과 정보
    - (구조는 위의 `CharacterSetEffectSetEffectSetEffectInfo` 과 같음)

<a id="character_beauty_equipment"></a>
## 장착 헤어, 성형, 피부 정보 조회 — `CHARACTER_BEAUTY_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/beauty-equipment` · 응답: `schemas.character.CharacterBeautyEquipment`

장착 중인 헤어, 성형, 피부 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_BEAUTY_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterBeautyEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/beauty-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterBeautyEquipment`)

- `date` *string* — 조회 기준일 (KST) (예: `2023-12-21T00:00+09:00`)
- `character_gender` *string* — 캐릭터 성별
- `character_class` *string* — 캐릭터 직업
- `character_hair` *CharacterBeautyEquipmentCharacterHair* — 캐릭터 헤어 정보<br>(제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
  - `hair_name` *string* — 헤어 명
  - `base_color` *string* — 헤어 베이스 컬러
  - `mix_color` *string* — 헤어 믹스 컬러
  - `mix_rate` *string* — 헤어 믹스 컬러의 염색 비율
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `character_face` *CharacterBeautyEquipmentCharacterFace* — 캐릭터 성형 정보<br>(제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
  - `face_name` *string* — 성형 명
  - `base_color` *string* — 성형 베이스 컬러
  - `mix_color` *string* — 성형 믹스 컬러
  - `mix_rate` *string* — 성형 믹스 컬러의 염색 비율
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `character_skin` *CharacterBeautyEquipmentCharacterSkin* — 캐릭터 피부 정보<br>(제로인 경우 알파, 엔젤릭버스터인 경우 일반 모드)
  - `skin_name` *string* — 피부 명
  - `color_style` *string* — 색상 계열
  - `hue` *integer* — 피부 색조
  - `saturation` *integer* — 피부 채도
  - `brightness` *integer* — 피부 명도
- `additional_character_hair` *CharacterBeautyEquipmentCharacterHair* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 헤어 정보
  - (구조는 위의 `CharacterBeautyEquipmentCharacterHair` 과 같음)
- `additional_character_face` *CharacterBeautyEquipmentCharacterFace* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 성형 정보
  - (구조는 위의 `CharacterBeautyEquipmentCharacterFace` 과 같음)
- `additional_character_skin` *CharacterBeautyEquipmentCharacterSkin* — 제로인 경우 베타, 엔젤릭버스터인 경우 드레스 업 모드에 적용 중인 피부 정보
  - (구조는 위의 `CharacterBeautyEquipmentCharacterSkin` 과 같음)

<a id="character_android_equipment"></a>
## 장착 안드로이드 정보 조회 — `CHARACTER_ANDROID_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/android-equipment` · 응답: `schemas.character.CharacterAndroidEquipment`

장착한 안드로이드 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_ANDROID_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterAndroidEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/android-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterAndroidEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `android_name` *string* — 안드로이드 명
- `android_nickname` *string* — 안드로이드 닉네임
- `android_icon` *string* — 안드로이드 아이콘
- `android_description` *string* — 안드로이드 아이템 설명
- `android_hair` *CharacterBeautyEquipmentCharacterHair* — 안드로이드 헤어 정보
  - `hair_name` *string* — 헤어 명
  - `base_color` *string* — 헤어 베이스 컬러
  - `mix_color` *string* — 헤어 믹스 컬러
  - `mix_rate` *string* — 헤어 믹스 컬러의 염색 비율
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `android_face` *CharacterBeautyEquipmentCharacterFace* — 안드로이드 성형 정보
  - `face_name` *string* — 성형 명
  - `base_color` *string* — 성형 베이스 컬러
  - `mix_color` *string* — 성형 믹스 컬러
  - `mix_rate` *string* — 성형 믹스 컬러의 염색 비율
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `android_skin` *CharacterBeautyEquipmentCharacterSkin* — 안드로이드 피부 정보
  - `skin_name` *string* — 피부 명
  - `color_style` *string* — 색상 계열
  - `hue` *integer* — 피부 색조
  - `saturation` *integer* — 피부 채도
  - `brightness` *integer* — 피부 명도
- `android_cash_item_equipment` *CharacterAndroidEquipmentAndroidCashItemEquipment[]* — 안드로이드 캐시 아이템 장착 정보
  - `cash_item_equipment_part` *string* — 안드로이드 캐시 아이템 부위 명
  - `cash_item_equipment_slot` *string* — 안드로이드 캐시 아이템 슬롯 위치
  - `cash_item_name` *string* — 안드로이드 캐시 아이템 명
  - `cash_item_icon` *string* — 안드로이드 캐시 아이템 아이콘
  - `cash_item_description` *string* — 안드로이드 캐시 아이템 설명
  - `cash_item_option` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption[]* — 안드로이드 캐시 아이템 옵션
    - `option_type` *string* — 옵션 타입
    - `option_value` *string* — 옵션 값
  - `date_expire` *string* — 안드로이드 캐시 아이템 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `date_option_expire` *string* — 안드로이드 캐시 아이템 옵션 유효 기간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
  - `cash_item_label` *string* — 안드로이드 캐시 아이템 라벨 정보 (스페셜라벨, 레드라벨, 블랙라벨, 마스터라벨)
  - `cash_item_coloring_prism` *CharacterAndroidEquipmentAndroidCashItemEquipmentCashItemColoringPrism* — 안드로이드 캐시 아이템 컬러링 프리즘 정보
    - `color_range` *string* — 컬러링 프리즘 색상 범위
    - `hue` *integer* — 컬러링 프리즘 색조
    - `saturation` *integer* — 컬러링 프리즘 채도
    - `value` *integer* — 컬러링 프리즘 명도
  - `android_item_gender` *string* — 아이템 장착 가능 성별
  - `freestyle_flag` *string* — 프리스타일 쿠폰 적용 여부 (0:미적용, 1:적용)
- `android_ear_sensor_clip_flag` *string* — 안드로이드 이어센서 클립 적용 여부
- `android_gender` *string* — 안드로이드 성별
- `android_grade` *string* — 안드로이드 등급
- `android_non_humanoid_flag` *string* — 비인간형 안드로이드 여부
- `android_shop_usable_flag` *string* — 잡화상점 기능 이용 가능 여부
- `preset_no` *integer* — 적용 중인 장비 프리셋 번호(number)
- `android_preset_1` *CharacterAndroidEquipmentAndroidPreset1* — 1번 프리셋 안드로이드 정보
  - `android_name` *string* — 안드로이드 명
  - `android_nickname` *string* — 안드로이드 닉네임
  - `android_icon` *string* — 안드로이드 아이콘
  - `android_description` *string* — 안드로이드 아이템 설명
  - `android_gender` *string* — 안드로이드 성별
  - `android_grade` *string* — 안드로이드 등급
  - `android_skin` *CharacterBeautyEquipmentCharacterSkin* — 안드로이드 피부 정보
    - (구조는 위의 `CharacterBeautyEquipmentCharacterSkin` 과 같음)
  - `android_hair` *CharacterBeautyEquipmentCharacterHair* — 안드로이드 헤어 정보
    - (구조는 위의 `CharacterBeautyEquipmentCharacterHair` 과 같음)
  - `android_face` *CharacterBeautyEquipmentCharacterFace* — 안드로이드 성형 정보
    - (구조는 위의 `CharacterBeautyEquipmentCharacterFace` 과 같음)
  - `android_ear_sensor_clip_flag` *string* — 안드로이드 이어센서 클립 적용 여부
  - `android_non_humanoid_flag` *string* — 비인간형 안드로이드 여부
  - `android_shop_usable_flag` *string* — 잡화상점 기능 이용 가능 여부
- `android_preset_2` *CharacterAndroidEquipmentAndroidPreset1* — 2번 프리셋 안드로이드 정보
  - (구조는 위의 `CharacterAndroidEquipmentAndroidPreset1` 과 같음)
- `android_preset_3` *CharacterAndroidEquipmentAndroidPreset1* — 3번 프리셋 안드로이드 정보
  - (구조는 위의 `CharacterAndroidEquipmentAndroidPreset1` 과 같음)

<a id="character_pet_equipment"></a>
## 장착 펫 정보 조회 — `CHARACTER_PET_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/pet-equipment` · 응답: `schemas.character.CharacterPetEquipment`

장착한 펫 및 펫 스킬, 장비 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_PET_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.CharacterPetEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/pet-equipment?ocid=<ocid>"
```

### 응답 필드 (`CharacterPetEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `pet_activate_flag` *string* — 활성화된 펫 유형 (0:캐릭터 펫, 1:월드 공유 펫)
- `pet_1_name` *string* — 펫1 명
- `pet_1_nickname` *string* — 펫1 닉네임
- `pet_1_icon` *string* — 펫1 아이콘
- `pet_1_description` *string* — 펫1 설명
- `pet_1_equipment` *CharacterPetEquipmentPet1Equipment* — 펫1 장착 정보
  - `item_name` *string* — 아이템 명
  - `item_icon` *string* — 아이템 아이콘
  - `item_description` *string* — 아이템 설명
  - `item_option` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption[]* — 아이템 표기상 옵션
    - `option_type` *string* — 옵션 타입
    - `option_value` *string* — 옵션 값
  - `scroll_upgrade` *integer* — 주문서 횟수
  - `scroll_upgradable` *integer* — 주문서 잔여 횟수
  - `item_shape` *string* — 아이템 외형
  - `item_shape_icon` *string* — 아이템 외형 아이콘
  - `item_date_expire` *string* — 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)
- `pet_1_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 펫1 펫 버프 자동스킬 정보
  - `skill_1` *string* — 첫 번째 슬롯에 등록된 자동 스킬
  - `skill_1_icon` *string* — 첫 번째 슬롯에 등록된 자동 스킬 아이콘
  - `skill_2` *string* — 두 번째 슬롯에 등록된 자동 스킬
  - `skill_2_icon` *string* — 두 번째 슬롯에 등록된 자동 스킬 아이콘
- `pet_1_pet_type` *string* — 펫1 원더 펫 종류
- `pet_1_skill` *string[]* — 펫1 펫 보유 스킬
- `pet_1_date_expire` *string* — 펫1 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
- `pet_1_appearance` *string* — 펫1 외형
- `pet_1_appearance_icon` *string* — 펫1 외형 아이콘
- `pet_2_name` *string* — 펫2 명
- `pet_2_nickname` *string* — 펫2 닉네임
- `pet_2_icon` *string* — 펫2 아이콘
- `pet_2_description` *string* — 펫2 설명
- `pet_2_equipment` *CharacterPetEquipmentPet1Equipment* — 펫2 장착 정보
  - (구조는 위의 `CharacterPetEquipmentPet1Equipment` 과 같음)
- `pet_2_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 펫2 펫 버프 자동 스킬 정보
  - (구조는 위의 `CharacterPetEquipmentPet1AutoSkill` 과 같음)
- `pet_2_pet_type` *string* — 펫2 원더 펫 종류
- `pet_2_skill` *string[]* — 펫2 펫 보유 스킬
- `pet_2_date_expire` *string* — 펫2 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
- `pet_2_appearance` *string* — 펫2 외형
- `pet_2_appearance_icon` *string* — 펫2 외형 아이콘
- `pet_3_name` *string* — 펫3 명
- `pet_3_nickname` *string* — 펫3 닉네임
- `pet_3_icon` *string* — 펫3 아이콘
- `pet_3_description` *string* — 펫3 설명
- `pet_3_equipment` *CharacterPetEquipmentPet1Equipment* — 펫3 장착 정보
  - (구조는 위의 `CharacterPetEquipmentPet1Equipment` 과 같음)
- `pet_3_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 펫3 펫 버프 자동 스킬 정보
  - (구조는 위의 `CharacterPetEquipmentPet1AutoSkill` 과 같음)
- `pet_3_pet_type` *string* — 펫3 원더 펫 종류
- `pet_3_skill` *string[]* — 펫3 펫 보유 스킬
- `pet_3_date_expire` *string* — 펫3 마법의 시간 (expired:만료, null:무제한) (KST, 시간 단위 데이터로 분은 일괄 0으로 표기) (예: `2023-12-21T17:00+09:00`)
- `pet_3_appearance` *string* — 펫3 외형
- `pet_3_appearance_icon` *string* — 펫3 외형 아이콘
- `world_share_pet_1_name` *string* — 월드 공유 펫1 명
- `world_share_pet_1_nickname` *string* — 월드 공유 펫1 닉네임
- `world_share_pet_1_icon` *string* — 월드 공유 펫1 아이콘
- `world_share_pet_1_description` *string* — 월드 공유 펫1 설명
- `world_share_pet_1_pet_type` *string* — 월드 공유 펫1 원더 펫 종류
- `world_share_pet_1_equipment_preset_no` *integer* — 월드 공유 펫1 장착 프리셋 번호
- `world_share_pet_1_equipment` *CharacterPetEquipmentPet1Equipment* — 월드 공유 펫1 장착 정보
  - (구조는 위의 `CharacterPetEquipmentPet1Equipment` 과 같음)
- `world_share_pet_1_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 월드 공유 펫1 버프 자동스킬 정보
  - (구조는 위의 `CharacterPetEquipmentPet1AutoSkill` 과 같음)
- `world_share_pet_1_skill` *string[]* — 월드 공유 펫1 펫 보유 스킬
- `world_share_pet_1_date_expire` *string* — 월드 공유 펫1 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
- `world_share_pet_1_appearance` *string* — 월드 공유 펫1 외형 명
- `world_share_pet_1_appearance_icon` *string* — 월드 공유 펫1 외형 아이콘
- `world_share_pet_2_name` *string* — 월드 공유 펫2 명
- `world_share_pet_2_nickname` *string* — 월드 공유 펫2 닉네임
- `world_share_pet_2_icon` *string* — 월드 공유 펫2 아이콘
- `world_share_pet_2_description` *string* — 월드 공유 펫2 설명
- `world_share_pet_2_pet_type` *string* — 월드 공유 펫2 원더 펫 종류
- `world_share_pet_2_equipment_preset_no` *integer* — 월드 공유 펫2 장착 프리셋 번호
- `world_share_pet_2_equipment` *CharacterPetEquipmentPet1Equipment* — 월드 공유 펫2 장착 정보
  - (구조는 위의 `CharacterPetEquipmentPet1Equipment` 과 같음)
- `world_share_pet_2_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 월드 공유 펫2 버프 자동스킬 정보
  - (구조는 위의 `CharacterPetEquipmentPet1AutoSkill` 과 같음)
- `world_share_pet_2_skill` *string[]* — 월드 공유 펫2 펫 보유 스킬
- `world_share_pet_2_date_expire` *string* — 월드 공유 펫2 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
- `world_share_pet_2_appearance` *string* — 월드 공유 펫2 외형 명
- `world_share_pet_2_appearance_icon` *string* — 월드 공유 펫2 외형 아이콘
- `world_share_pet_3_name` *string* — 월드 공유 펫3 명
- `world_share_pet_3_nickname` *string* — 월드 공유 펫3 닉네임
- `world_share_pet_3_icon` *string* — 월드 공유 펫3 아이콘
- `world_share_pet_3_description` *string* — 월드 공유 펫3 설명
- `world_share_pet_3_pet_type` *string* — 월드 공유 펫3 원더 펫 종류
- `world_share_pet_3_equipment_preset_no` *integer* — 월드 공유 펫3 장착 프리셋 번호
- `world_share_pet_3_equipment` *CharacterPetEquipmentPet1Equipment* — 월드 공유 펫3 장착 정보
  - (구조는 위의 `CharacterPetEquipmentPet1Equipment` 과 같음)
- `world_share_pet_3_auto_skill` *CharacterPetEquipmentPet1AutoSkill* — 월드 공유 펫3 버프 자동스킬 정보
  - (구조는 위의 `CharacterPetEquipmentPet1AutoSkill` 과 같음)
- `world_share_pet_3_skill` *string[]* — 월드 공유 펫3 펫 보유 스킬
- `world_share_pet_3_date_expire` *string* — 월드 공유 펫3 마법의 시간 (KST, 시간 단위 데이터로 분은 일괄 0으로 표기)
- `world_share_pet_3_appearance` *string* — 월드 공유 펫3 외형 명
- `world_share_pet_3_appearance_icon` *string* — 월드 공유 펫3 외형 아이콘
- `world_share_pet_equipment_preset` *CharacterPetEquipmentWorldSharePetEquipmentPreset* — 월드 펫 장착 아이템 프리셋 정보
  - `preset_no` *integer* — 프리셋 번호
  - `slot_no` *integer* — 장착 슬롯 번호
  - `item_name` *string* — 아이템 명
  - `item_icon` *string* — 아이템 아이콘
  - `item_description` *string* — 아이템 설명
  - `item_option` *CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption[]* — 아이템의 표기상 옵션
    - (구조는 위의 `CharacterCashItemEquipmentCashItemEquipmentBaseCashItemOption` 과 같음)
  - `scroll_upgrade` *integer* — 주문서 횟수
  - `scroll_upgradable` *integer* — 주문서 잔여 횟수
  - `item_shape` *string* — 아이템 외형 명
  - `item_shape_icon` *string* — 아이템 외형 아이콘
  - `item_date_expire` *string* — 아이템 만료시간 (KST, 분 단위는 일괄 0으로 표기, null:무제한, -1:미착용)
- `petite_luna_pet_skill` *CharacterPetEquipmentPetiteLunaPetSkill[]* — 루나 쁘띠 펫 스킬 정보
  - `skill_name` *string* — 스킬 명
  - `skill_description` *string* — 스킬 설명
  - `skill_effect` *string* — 스킬 효과 설명
  - `skill_icon` *string* — 스킬 아이콘

<a id="character_skill"></a>
## 스킬 정보 조회 — `CHARACTER_SKILL`

`GET https://open.api.nexon.com/maplestory/v1/character/skill` · 응답: `schemas.character.CharacterSkill`

캐릭터 스킬과 하이퍼 스킬 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |
| `character_skill_grade` | `character_skill_grade` | query | O | 조회하고자 하는 전직 차수<br>- 0: 0차 스킬 및 제로 공용스킬<br>- 1: 1차 스킬<br>- 1.5: 1.5차 스킬<br>- 2: 2차 스킬<br>- 2.5: 2.5차 스킬<br>- 3: 3차 스킬<br>- 4: 4차 스킬 및 제로 알파/베타 스킬<br>- hyperpassive: 하이퍼 패시브 스킬<br>- hyperactive: 하이퍼 액티브 스킬<br>- 5: 5차 스킬<br>- 6: 6차 스킬<br>허용 값: `0`, `1`, `1.5`, `2`, `2.5`, `3`, `4`, `hyperpassive`, `hyperactive`, `5`, `6` |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_SKILL, api_key, ocid='<ocid>', character_skill_grade='0')  # → schemas.character.CharacterSkill
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/skill?ocid=<ocid>&character_skill_grade=0"
```

### 응답 필드 (`CharacterSkill`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `character_skill_grade` *string* — 스킬 전직 차수
- `character_skill` *CharacterSkillCharacterSkill[]* — 스킬 정보
  - `skill_name` *string* — 스킬 명
  - `skill_description` *string* — 스킬 설명
  - `skill_level` *integer* — 스킬 레벨
  - `skill_effect` *string* — 스킬 레벨 별 효과 설명
  - `skill_effect_next` *string* — 다음 스킬 레벨 효과 설명
  - `skill_icon` *string* — 스킬 아이콘
  - `cutin_name` *string* — 컷인 이펙트 명
  - `cutin_description` *string* — 컷인 이펙트 설명
  - `cutin_icon` *string* — 컷인 이펙트 아이콘

<a id="character_link_skill"></a>
## 장착 링크 스킬 정보 조회 — `CHARACTER_LINK_SKILL`

`GET https://open.api.nexon.com/maplestory/v1/character/link-skill` · 응답: `schemas.character.CharacterLinkSkill`

장착 링크 스킬 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_LINK_SKILL, api_key, ocid='<ocid>')  # → schemas.character.CharacterLinkSkill
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/link-skill?ocid=<ocid>"
```

### 응답 필드 (`CharacterLinkSkill`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `character_link_skill` *CharacterLinkSkillCharacterLinkSkill[]* — 링크 스킬 정보
  - `skill_name` *string* — 스킬 명
  - `skill_description` *string* — 스킬 설명
  - `skill_level` *integer* — 스킬 레벨
  - `skill_effect` *string* — 스킬 효과
  - `skill_effect_next` *string* — 다음 레벨의 스킬 효과
  - `skill_icon` *string* — 스킬 아이콘
- `character_link_skill_preset_1` *CharacterLinkSkillCharacterLinkSkillPreset1[]* — 링크 스킬 1번 프리셋 정보
  - `skill_name` *string* — 스킬 명
  - `skill_description` *string* — 스킬 설명
  - `skill_level` *integer* — 스킬 레벨
  - `skill_effect` *string* — 스킬 효과
  - `skill_icon` *string* — 스킬 아이콘
- `character_link_skill_preset_2` *CharacterLinkSkillCharacterLinkSkillPreset1[]* — 링크 스킬 2번 프리셋 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)
- `character_link_skill_preset_3` *CharacterLinkSkillCharacterLinkSkillPreset1[]* — 링크 스킬 3번 프리셋 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)
- `character_owned_link_skill` *CharacterLinkSkillCharacterLinkSkillPreset1* — 내 링크 스킬 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)
- `character_owned_link_skill_preset_1` *CharacterLinkSkillCharacterLinkSkillPreset1* — 내 링크 스킬 1번 프리셋 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)
- `character_owned_link_skill_preset_2` *CharacterLinkSkillCharacterLinkSkillPreset1* — 내 링크 스킬 2번 프리셋 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)
- `character_owned_link_skill_preset_3` *CharacterLinkSkillCharacterLinkSkillPreset1* — 내 링크 스킬 3번 프리셋 정보
  - (구조는 위의 `CharacterLinkSkillCharacterLinkSkillPreset1` 과 같음)

<a id="character_vmatrix"></a>
## V매트릭스 정보 조회 — `CHARACTER_VMATRIX`

`GET https://open.api.nexon.com/maplestory/v1/character/vmatrix` · 응답: `schemas.character.CharacterVMatrix`

V매트릭스 슬롯 정보와 장착한 V코어 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_VMATRIX, api_key, ocid='<ocid>')  # → schemas.character.CharacterVMatrix
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/vmatrix?ocid=<ocid>"
```

### 응답 필드 (`CharacterVMatrix`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `character_v_core_equipment` *CharacterVMatrixCharacterVCoreEquipment[]* — V코어 정보
  - `slot_id` *string* — 슬롯 인덱스
  - `slot_level` *integer* — 슬롯 레벨<br>- 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    - 12월 18일 이전 데이터: 과거 적재된 값이 응답됩니다.
    - 12월 18일 이후 데이터: 0으로 응답됩니다.
  - `v_core_name` *string* — 코어 명
  - `v_core_type` *string* — 코어 타입
  - `v_core_level` *integer* — 코어 레벨
  - `v_core_skill_1` *string* — 코어에 해당하는 스킬 명<br>- 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    - 12월 18일 이전 데이터: 과거 적재된 값이 응답됩니다.
    - 12월 18일 이후 데이터: null로 응답됩니다.
  - `v_core_skill_2` *string* — (강화 코어인 경우) 코어에 해당하는 두 번째 스킬 명<br>- 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    - 12월 18일 이전 데이터: 과거 적재된 값이 응답됩니다.
    - 12월 18일 이후 데이터: null로 응답됩니다.
  - `v_core_skill_3` *string* — (강화 코어인 경우) 코어에 해당하는 세 번째 스킬 명<br>- 2025년 12월 18일 점검 이후부터 사용하지 않는 항목입니다.
    - 12월 18일 이전 데이터: 과거 적재된 값이 응답됩니다.
    - 12월 18일 이후 데이터: null로 응답됩니다.
- `character_v_matrix_remain_slot_upgrade_point` *integer* — 캐릭터 잔여 매트릭스 강화 포인트
- `character_v_core_equipment_preset_1` *CharacterVMatrixCharacterVCoreEquipmentPreset1[]* — 프리셋 1의 V코어 정보
  - `v_core_name` *string* — 코어 명
  - `v_core_type` *string* — 코어 타입
  - `v_core_level` *integer* — 코어의 레벨
- `character_v_core_equipment_preset_2` *CharacterVMatrixCharacterVCoreEquipmentPreset1[]* — 프리셋 2의 V코어 정보
  - (구조는 위의 `CharacterVMatrixCharacterVCoreEquipmentPreset1` 과 같음)
- `character_v_core_equipment_preset_3` *CharacterVMatrixCharacterVCoreEquipmentPreset1[]* — 프리셋 3의 V코어 정보
  - (구조는 위의 `CharacterVMatrixCharacterVCoreEquipmentPreset1` 과 같음)
- `character_v_core_equipment_preset_4` *CharacterVMatrixCharacterVCoreEquipmentPreset1[]* — 프리셋 4의 V코어 정보
  - (구조는 위의 `CharacterVMatrixCharacterVCoreEquipmentPreset1` 과 같음)
- `character_v_core_equipment_preset_5` *CharacterVMatrixCharacterVCoreEquipmentPreset1[]* — 프리셋 5의 V코어 정보
  - (구조는 위의 `CharacterVMatrixCharacterVCoreEquipmentPreset1` 과 같음)

<a id="character_hexamatrix"></a>
## HEXA 코어 정보 조회 — `CHARACTER_HEXAMATRIX`

`GET https://open.api.nexon.com/maplestory/v1/character/hexamatrix` · 응답: `schemas.character.CharacterHexaMatrix`

HEXA 매트릭스에 장착한 HEXA 코어 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_HEXAMATRIX, api_key, ocid='<ocid>')  # → schemas.character.CharacterHexaMatrix
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/hexamatrix?ocid=<ocid>"
```

### 응답 필드 (`CharacterHexaMatrix`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_hexa_core_equipment` *CharacterHexaMatrixCharacterHexaCoreEquipment[]* — HEXA 코어 정보
  - `hexa_core_name` *string* — 코어 명
  - `hexa_core_level` *integer* — 코어 레벨
  - `hexa_core_event_level` *integer* — 코어 이벤트 레벨
  - `hexa_core_type` *string* — 코어 타입
  - `linked_skill` *CharacterHexaMatrixCharacterHexaCoreEquipmentLinkedSkill[]* — 연결된 스킬
    - `hexa_skill_id` *string* — HEXA 스킬 명

<a id="character_hexamatrix_stat"></a>
## HEXA 매트릭스 설정 HEXA 스탯 정보 조회 — `CHARACTER_HEXAMATRIX_STAT`

`GET https://open.api.nexon.com/maplestory/v1/character/hexamatrix-stat` · 응답: `schemas.character.CharacterHexaMatrixStat`

HEXA 매트릭스에 설정한 HEXA 스탯 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_HEXAMATRIX_STAT, api_key, ocid='<ocid>')  # → schemas.character.CharacterHexaMatrixStat
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/hexamatrix-stat?ocid=<ocid>"
```

### 응답 필드 (`CharacterHexaMatrixStat`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `character_hexa_stat_core` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — HEXA 스탯 I 코어 정보
  - `slot_id` *string* — 슬롯 인덱스
  - `main_stat_name` *string* — 메인 스탯 명
  - `sub_stat_name_1` *string* — 첫 번째 서브 명
  - `sub_stat_name_2` *string* — 두 번째 서브 명
  - `main_stat_level` *integer* — 메인 스탯 레벨
  - `sub_stat_level_1` *integer* — 첫 번째 서브 레벨
  - `sub_stat_level_2` *integer* — 두 번째 서브 레벨
  - `stat_grade` *integer* — 스탯 코어 등급
- `character_hexa_stat_core_2` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — HEXA 스탯 II 코어 정보
  - (구조는 위의 `CharacterHexaMatrixStatCharacterHexaStatCore` 과 같음)
- `character_hexa_stat_core_3` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — HEXA 스탯 III 코어 정보
  - (구조는 위의 `CharacterHexaMatrixStatCharacterHexaStatCore` 과 같음)
- `preset_hexa_stat_core` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — 프리셋 HEXA 스탯 I 코어 정보
  - (구조는 위의 `CharacterHexaMatrixStatCharacterHexaStatCore` 과 같음)
- `preset_hexa_stat_core_2` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — 프리셋 HEXA 스탯 II 코어 정보
  - (구조는 위의 `CharacterHexaMatrixStatCharacterHexaStatCore` 과 같음)
- `preset_hexa_stat_core_3` *CharacterHexaMatrixStatCharacterHexaStatCore[]* — 프리셋 HEXA 스탯 III 코어 정보
  - (구조는 위의 `CharacterHexaMatrixStatCharacterHexaStatCore` 과 같음)

<a id="character_dojang"></a>
## 무릉도장 최고 기록 정보 조회 — `CHARACTER_DOJANG`

`GET https://open.api.nexon.com/maplestory/v1/character/dojang` · 응답: `schemas.character.CharacterDojang`

캐릭터 무릉도장 최고 기록 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_DOJANG, api_key, ocid='<ocid>')  # → schemas.character.CharacterDojang
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/dojang?ocid=<ocid>"
```

### 응답 필드 (`CharacterDojang`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `character_class` *string* — 캐릭터 직업
- `world_name` *string* — 월드 명
- `dojang_best_floor` *integer* — 무릉도장 최고 기록 층수
- `date_dojang_record` *string* — 무릉도장 최고 기록 달성 일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `dojang_best_time` *integer* — 무릉도장 최고 층수 클리어에 걸린 시간 (초)

<a id="character_other_stat"></a>
## 기타 능력치 영향 요소 정보 조회 — `CHARACTER_OTHER_STAT`

`GET https://open.api.nexon.com/maplestory/v1/character/other-stat` · 응답: `schemas.character.CharacterOtherStat`

능력치에 영향을 주는 요소 중 다른 조회에서 능력치 확인이 어려운 정보를 조회합니다. <br>2025년 08월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_OTHER_STAT, api_key, ocid='<ocid>')  # → schemas.character.CharacterOtherStat
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/other-stat?ocid=<ocid>"
```

### 응답 필드 (`CharacterOtherStat`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
- `other_stat` *CharacterOtherStatOtherStat[]* — 능력치에 영향을 주는 요소 및 스탯 정보
  - `other_stat_type` *string* — 스탯 타입
  - `stat_info` *CharacterStatFinalStat[]* — 스탯 정보
    - `stat_name` *string* — 스탯 명 (예: `최소 스탯 공격력`)
    - `stat_value` *string* — 스탯 값 (예: `43.75`)

<a id="character_ring_exchange_skill_equipment"></a>
## 링 익스체인지 스킬 등록 장비 조회 — `CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/ring-exchange-skill-equipment` · 응답: `schemas.character.RingExchangeSkillEquipment`

링 익스체인지 스킬 등록 장비를 조회합니다. <br>2025년 08월 21일부터 2026년 3월 18일까지의 데이터를 조회할 수 있습니다.<br>2026년 3월 19일부터는 예비 특수 반지 장착 정보 조회를 사용해주세요.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.RingExchangeSkillEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/ring-exchange-skill-equipment?ocid=<ocid>"
```

### 응답 필드 (`RingExchangeSkillEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
- `character_class` *string* — 캐릭터 직업
- `special_ring_exchange_name` *string* — 링 익스체인지에 등록된 특수 반지
- `special_ring_exchange_level` *integer* — 링 익스체인지에 등록된 특수 반지 레벨
- `special_ring_exchange_icon` *string* — 링 익스체인지에 등록된 특수 반지 아이콘
- `special_ring_exchange_description` *string* — 링 익스체인지에 등록된 특수 반지 설명

<a id="character_ring_reserve_skill_equipment"></a>
## 예비 특수 반지 장착 정보 조회 — `CHARACTER_RING_RESERVE_SKILL_EQUIPMENT`

`GET https://open.api.nexon.com/maplestory/v1/character/ring-reserve-skill-equipment` · 응답: `schemas.character.RingReserveSkillEquipment`

예비 특수 반지 장착 정보를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.CHARACTER_RING_RESERVE_SKILL_EQUIPMENT, api_key, ocid='<ocid>')  # → schemas.character.RingReserveSkillEquipment
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/character/ring-reserve-skill-equipment?ocid=<ocid>"
```

### 응답 필드 (`RingReserveSkillEquipment`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기)
- `character_class` *string* — 캐릭터 직업
- `special_ring_reserve_name` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지
- `special_ring_reserve_level` *integer* — 예비 특수 반지 슬롯에 장착한 특수 반지 레벨
- `special_ring_reserve_icon` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지 아이콘
- `special_ring_reserve_description` *string* — 예비 특수 반지 슬롯에 장착한 특수 반지 설명
