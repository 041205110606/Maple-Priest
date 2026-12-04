# 메이플스토리 확률 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/history.yaml](specs/history.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/17_ko_script20261022040249.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/history.py`

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`LEGACY_OUID`](#legacy_ouid) | `GET /maplestory/legacy/ouid` | 계정 식별자(ouid) 조회 (구 API KEY 사용) | `User` |
| [`OUID`](#ouid) | `GET /maplestory/v1/ouid` | 계정 식별자(ouid) 조회 | `User` |
| [`HISTORY_STARFORCE`](#history_starforce) | `GET /maplestory/v1/history/starforce` | 스타포스 강화 결과 조회 | `StarforceHistory` |
| [`HISTORY_POTENTIAL`](#history_potential) | `GET /maplestory/v1/history/potential` | 잠재능력 재설정 이용 결과 조회 | `PotentialHistory` |
| [`HISTORY_CUBE`](#history_cube) | `GET /maplestory/v1/history/cube` | 큐브 및 특수 재화 사용 결과 조회 | `CubeHistory` |
| [`HISTORY_SOUL_POTENTIAL`](#history_soul_potential) | `GET /maplestory/v1/history/soul-potential` | 소울 잠재능력 재설정 이용 결과 조회 | `SoulPotentialHistory` |

<a id="legacy_ouid"></a>
## 계정 식별자(ouid) 조회 (구 API KEY 사용) — `LEGACY_OUID`

`GET https://open.api.nexon.com/maplestory/legacy/ouid` · 응답: `schemas.history.User`

계정 식별자(ouid)를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| `x_nxopen_legacy_api_key` | `x-nxopen-legacy-api-key` | header | O | 구 개발자센터 API KEY |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.LEGACY_OUID, None, x_nxopen_legacy_api_key='<x-nxopen-legacy-api-key>')  # → schemas.history.User
```

```bash
curl -H "x-nxopen-legacy-api-key: <x-nxopen-legacy-api-key>" "https://open.api.nexon.com/maplestory/legacy/ouid"
```

### 응답 필드 (`User`)

- `ouid` *string* — 유저식별자 (예: `string`)

<a id="ouid"></a>
## 계정 식별자(ouid) 조회 — `OUID`

`GET https://open.api.nexon.com/maplestory/v1/ouid` · 응답: `schemas.history.User`

계정 식별자(ouid)를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.OUID, api_key)  # → schemas.history.User
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ouid"
```

### 응답 필드 (`User`)

- `ouid` *string* — 유저식별자 (예: `string`)

<a id="history_starforce"></a>
## 스타포스 강화 결과 조회 — `HISTORY_STARFORCE`

`GET https://open.api.nexon.com/maplestory/v1/history/starforce` · 응답: `schemas.history.StarforceHistory`

스타포스 강화 결과를 조회합니다.<br>
- 스타포스 강화 결과는 2023년 12월 27일 데이터부터 조회 가능하며, 최대 2년동안의 데이터만 제공됩니다.
- 스타포스 확률 정보는 최대 5분 후 확인 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `count` | `count` | query | O | 한번에 가져오려는 결과의 갯수(최소 10, 최대 1000) |
| `date` | `date` | query |  | 조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력) |
| `cursor` | `cursor` | query |  | 페이징 처리를 위한 cursor. <br> 응답 값으로 받은 next_cursor를 사용하여 다음 데이터 리스트를 조회합니다. <br> (date와 cursor 파라미터 중 1개 이상은 필수 입력) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.HISTORY_STARFORCE, api_key, count='10')  # → schemas.history.StarforceHistory
# 선택 인자: date, cursor
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/history/starforce?count=10"
```

### 응답 필드 (`StarforceHistory`)

- `count` *number* — 결과 건 수
- `next_cursor` *string* — 페이징 처리를 위한 cursor
- `starforce_history` *StarforceHistoryStarforceHistory[]* — 스타포스 히스토리
  - `id` *string* — 스타포스 히스토리 식별자
  - `item_upgrade_result` *string* — 강화 시도 결과
  - `before_starforce_count` *integer* — 강화 시도 전 스타포스 수치
  - `after_starforce_count` *integer* — 강화 시도 후 스타포스 수치
  - `starcatch_result` *string* — 스타 캐치
  - `superior_item_flag` *string* — 슈페리얼 장비
  - `destroy_defence` *string* — 파괴 방지
  - `chance_time` *string* — 찬스 타임
  - `event_field_flag` *string* — 파괴 방지 필드 이벤트
  - `upgrade_item` *string* — 사용 주문서 및 특수 재화 명
  - `protect_shield` *string* — 프로텍트 실드
  - `bonus_stat_upgrade` *string* — 보너스 스탯 부여 아이템 여부
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `target_item` *string* — 대상 장비 아이템 명
  - `date_create` *string* — 강화 일시 (KST) (예: `2023-12-21T17:28:31.000+09:00`)
  - `starforce_event_list` *StarforceHistoryStarforceHistoryStarforceEventList[]* — 진행 중인 스타포스 강화 이벤트 정보
    - `success_rate` *string* — 이벤트 성공 확률
    - `destroy_decrease_rate` *string* — 이벤트 파괴 확률 감소율
    - `cost_discount_rate` *string* — 이벤트 비용 할인율
    - `plus_value` *string* — 이벤트 강화 수치 가중값
    - `starforce_event_range` *string* — 이벤트 적용 강화 시도 가능한 n성 범위
    - `recovery_cost_discount_rate` *string* — 흔적 복구 비용 할인율

<a id="history_potential"></a>
## 잠재능력 재설정 이용 결과 조회 — `HISTORY_POTENTIAL`

`GET https://open.api.nexon.com/maplestory/v1/history/potential` · 응답: `schemas.history.PotentialHistory`

잠재능력 재설정 이용 결과를 조회합니다.<br>
- 잠재능력 재설정 이용 결과는 2024년 01월 25일 데이터부터 조회 가능하며, 최대 2년동안의 데이터만 제공됩니다.
- 잠재능력 재설정 정보는 최대 30분 후 확인 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `count` | `count` | query | O | 한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다. |
| `date` | `date` | query |  | 조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력) |
| `cursor` | `cursor` | query |  | 페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.HISTORY_POTENTIAL, api_key, count='10')  # → schemas.history.PotentialHistory
# 선택 인자: date, cursor
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/history/potential?count=10"
```

### 응답 필드 (`PotentialHistory`)

- `count` *number* — 결과 건 수
- `next_cursor` *string* — 페이징 처리를 위한 cursor
- `potential_history` *PotentialHistoryPotentialHistory[]* — 잠재능력 재설정 히스토리
  - `id` *string* — 잠재능력 재설정 히스토리 식별자
  - `character_name` *string* — 캐릭터 명
  - `date_create` *string* — 사용 일시 (KST) (예: `2024-01-25T17:28:31.000+09:00`)
  - `potential_type` *string* — 대상 잠재능력 타입 (잠재능력, 에디셔널 잠재능력)
  - `item_upgrade_result` *string* — 사용 결과
  - `miracle_time_flag` *string* — 미라클 타임 적용 여부
  - `item_equipment_part` *string* — 장비 분류
  - `item_level` *number* — 장비 레벨
  - `target_item` *string* — 잠재능력 재설정 장비 명
  - `potential_option_grade` *string* — 잠재능력 등급
  - `additional_potential_option_grade` *string* — 에디셔널 잠재능력 등급
  - `upgrade_guarantee` *boolean* — 천장에 도달하여 확정 등급 상승한 여부
  - `upgrade_guarantee_count` *number* — 현재까지 쌓은 스택
  - `before_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 전 잠재능력 옵션
    - `value` *string* — 옵션 명
    - `grade` *string* — 옵션 등급
  - `before_additional_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 전 에디셔널 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)
  - `after_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 후 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)
  - `after_additional_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 후 에디셔널 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)

<a id="history_cube"></a>
## 큐브 및 특수 재화 사용 결과 조회 — `HISTORY_CUBE`

`GET https://open.api.nexon.com/maplestory/v1/history/cube` · 응답: `schemas.history.CubeHistory`

큐브 사용 결과를 조회합니다.<br>
- 큐브 사용 결과는 최근 2년 데이터만 조회 가능합니다.
- 큐브 확률 정보는 최대 30분 후 확인 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `count` | `count` | query | O | 한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다. |
| `date` | `date` | query |  | 조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력) |
| `cursor` | `cursor` | query |  | 페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.HISTORY_CUBE, api_key, count='10')  # → schemas.history.CubeHistory
# 선택 인자: date, cursor
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/history/cube?count=10"
```

### 응답 필드 (`CubeHistory`)

- `count` *number* — 결과 건 수
- `next_cursor` *string* — 페이징 처리를 위한 cursor
- `cube_history` *CubeHistoryCubeHistory[]* — 큐브 및 특수 재화 히스토리
  - `id` *string* — 큐브 및 특수 재화 히스토리 식별자
  - `character_name` *string* — 캐릭터 명
  - `date_create` *string* — 사용 일시 (KST) (예: `2023-12-21T17:28:31.000+09:00`)
  - `cube_type` *string* — 사용 큐브 및 특수 재화
  - `item_upgrade_result` *string* — 사용 결과
  - `miracle_time_flag` *string* — 미라클 타임 적용 여부
  - `item_equipment_part` *string* — 장비 분류
  - `item_level` *number* — 장비 레벨
  - `target_item` *string* — 큐브 및 특수 재화 사용한 장비
  - `potential_option_grade` *string* — 잠재능력 등급
  - `additional_potential_option_grade` *string* — 에디셔널 잠재능력 등급
  - `upgrade_guarantee` *boolean* — 천장에 도달하여 확정 등급 상승한 여부
  - `upgrade_guarantee_count` *number* — 현재까지 쌓은 스택
  - `before_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 전 잠재능력 옵션
    - `value` *string* — 옵션 명
    - `grade` *string* — 옵션 등급
  - `before_additional_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 전 에디셔널 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)
  - `after_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 후 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)
  - `after_additional_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 후 에디셔널 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)

<a id="history_soul_potential"></a>
## 소울 잠재능력 재설정 이용 결과 조회 — `HISTORY_SOUL_POTENTIAL`

`GET https://open.api.nexon.com/maplestory/v1/history/soul-potential` · 응답: `schemas.history.SoulPotentialHistory`

소울 잠재능력 재설정 이용 결과를 조회합니다.<br>
- 소울 잠재능력 재설정 이용 결과는 최근 2년 데이터만 조회 가능합니다. - 소울 잠재능력 재설정 이용 정보는 최대 30분 후 확인 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `count` | `count` | query | O | 한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다. |
| `date` | `date` | query |  | 조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력) |
| `cursor` | `cursor` | query |  | 페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.HISTORY_SOUL_POTENTIAL, api_key, count='10')  # → schemas.history.SoulPotentialHistory
# 선택 인자: date, cursor
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/history/soul-potential?count=10"
```

### 응답 필드 (`SoulPotentialHistory`)

- `count` *number* — 결과 건 수
- `next_cursor` *string* — 페이징 처리를 위한 cursor
- `soul_potential_history` *SoulPotentialHistorySoulPotentialHistory[]* — 소울 잠재능력 재설정 히스토리
  - `id` *string* — 소울 잠재능력 재설정 히스토리 식별자
  - `character_name` *string* — 캐릭터 명
  - `date_create` *string* — 사용 일시 (KST) (예: `2024-01-25T17:28:31.000+09:00`)
  - `item_upgrade_result` *string* — 사용 결과
  - `miracle_time_flag` *string* — 미라클 타임 적용 여부
  - `soul_potential_amplified_grade` *integer* — 소울 증폭 단계
  - `target_item` *string* — 소울 잠재능력 재설정 장비 명
  - `soul_potential_grade` *string* — 소울 잠재능력 등급
  - `upgrade_guarantee` *boolean* — 천장에 도달하여 확정 등급 상승한 여부
  - `upgrade_guarantee_count` *number* — 현재까지 쌓은 스택
  - `before_soul_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 전 소울 잠재능력 옵션
    - `value` *string* — 옵션 명
    - `grade` *string* — 옵션 등급
  - `after_soul_potential_option` *PotentialHistoryPotentialHistoryBeforePotentialOption[]* — 사용 후 소울 잠재능력 옵션
    - (구조는 위의 `PotentialHistoryPotentialHistoryBeforePotentialOption` 과 같음)
