# 메이플스토리 유니온 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/union.yaml](specs/union.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/15_ko_script20260618050040.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/union.py`

## 공통 안내

- 메이플스토리 게임 데이터는 평균 15분 후 확인 가능합니다.
- 과거 데이터는 원하는 일자를 입력해 조회할 수 있으며, 전일 데이터는 다음날 오전 2시부터 확인할 수 있습니다. (12월 22일 데이터 조회 시, 22일 00시부터 23일 00시 사이 데이터가 조회 됩니다.)
- 게임 콘텐츠 변경으로 ocid가 변경될 수 있습니다. ocid 기반 서비스 갱신 시 유의해 주시길 바랍니다.
- 해당 API는 메이플스토리 한국의 데이터가 제공됩니다.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`USER_UNION`](#user_union) | `GET /maplestory/v1/user/union` | 유니온 정보 조회 | `Union` |
| [`USER_UNION_RAIDER`](#user_union_raider) | `GET /maplestory/v1/user/union-raider` | 유니온 공격대 정보 조회 | `UnionRaider` |
| [`USER_UNION_ARTIFACT`](#user_union_artifact) | `GET /maplestory/v1/user/union-artifact` | 유니온 아티팩트 정보 조회 | `UnionArtifact` |
| [`USER_UNION_CHAMPION`](#user_union_champion) | `GET /maplestory/v1/user/union-champion` | 유니온 챔피언 정보 조회 | `UnionChampion` |

<a id="user_union"></a>
## 유니온 정보 조회 — `USER_UNION`

`GET https://open.api.nexon.com/maplestory/v1/user/union` · 응답: `schemas.union.Union`

유니온 레벨 및 유니온 등급 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.USER_UNION, api_key, ocid='<ocid>')  # → schemas.union.Union
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/user/union?ocid=<ocid>"
```

### 응답 필드 (`Union`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `union_level` *integer* — 유니온 레벨
- `union_grade` *string* — 유니온 등급
- `union_artifact_level` *integer* — 아티팩트 레벨
- `union_artifact_exp` *integer* — 보유 아티팩트 경험치
- `union_artifact_point` *integer* — 보유 아티팩트 포인트

<a id="user_union_raider"></a>
## 유니온 공격대 정보 조회 — `USER_UNION_RAIDER`

`GET https://open.api.nexon.com/maplestory/v1/user/union-raider` · 응답: `schemas.union.UnionRaider`

유니온에 배치된 공격대원 효과 및 공격대 점령 효과 등 상세 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.USER_UNION_RAIDER, api_key, ocid='<ocid>')  # → schemas.union.UnionRaider
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/user/union-raider?ocid=<ocid>"
```

### 응답 필드 (`UnionRaider`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `union_raider_stat` *string[]* — 유니온 공격대원 효과
- `union_state_stat` *string[]* — 적용 중인 유니온 스탯 효과
- `union_state_stat_preset` *UnionRaiderUnionStateStatPreset[]* — 프리셋 별 유니온 스탯 효과
  - `preset_no` *integer* — 프리셋 번호
  - `union_state_stat` *string[]* — 유니온 스탯 효과
- `union_max_point` *integer* — 총 유니온 포인트
- `union_occupied_stat` *string[]* — 유니온 공격대 점령 효과
- `union_inner_stat` *UnionRaiderUnionInnerStat[]* — 유니온 공격대 배치
  - `stat_field_id` *string* — 공격대 배치 위치 (11시 방향부터 시계 방향 순서대로 0~7)
  - `stat_field_effect` *string* — 해당 지역 점령 효과
- `union_block` *UnionRaiderUnionBlock[]* — 유니온 블록 정보
  - `block_type` *string* — 블록 모양 (전사, 마법사, 궁수, 도적, 해적, 메이플m, 하이브리드)
  - `block_class` *string* — 블록 해당 캐릭터 직업
  - `block_level` *string* — 블록 해당 캐릭터 레벨
  - `block_control_point` *UnionRaiderUnionBlockBlockControlPoint* — 블록 기준점 좌표
    - 중앙 4칸 중 오른쪽 아래 칸이 x : 0, y : 0 포지션
    - 좌측으로 1칸씩 이동하면 x가 1씩 감소
    - 우측으로 1칸씩 이동하면 x가 1씩 증가
    - 아래로 1칸씩 이동하면 y가 1씩 감소
    - 위로 1칸씩 이동하면 y가 1씩 증가
    - `x` *integer* — 블록 기준점 X좌표
    - `y` *integer* — 블록 기준점 Y좌표
  - `block_position` *UnionRaiderUnionBlockBlockControlPoint[]* — 블록이 차지하고 있는 영역 좌표들 (null:미 배치 시)
    - (구조는 위의 `UnionRaiderUnionBlockBlockControlPoint` 과 같음)
- `use_preset_no` *integer* — 적용 중인 프리셋 번호
- `union_raider_preset_1` *UnionRaiderUnionRaiderPreset1* — 유니온 프리셋 1번 정보
  - `union_raider_stat` *string[]* — 유니온 공격대원 효과
  - `union_occupied_stat` *string[]* — 유니온 공격대 점령 효과
  - `union_inner_stat` *UnionRaiderUnionInnerStat[]* — 유니온 공격대 배치
    - (구조는 위의 `UnionRaiderUnionInnerStat` 과 같음)
  - `union_block` *UnionRaiderUnionBlock[]* — 유니온 블록 정보
    - (구조는 위의 `UnionRaiderUnionBlock` 과 같음)
- `union_raider_preset_2` *UnionRaiderUnionRaiderPreset1* — 유니온 프리셋 2번 정보
  - (구조는 위의 `UnionRaiderUnionRaiderPreset1` 과 같음)
- `union_raider_preset_3` *UnionRaiderUnionRaiderPreset1* — 유니온 프리셋 3번 정보
  - (구조는 위의 `UnionRaiderUnionRaiderPreset1` 과 같음)
- `union_raider_preset_4` *UnionRaiderUnionRaiderPreset1* — 유니온 프리셋 4번 정보
  - (구조는 위의 `UnionRaiderUnionRaiderPreset1` 과 같음)
- `union_raider_preset_5` *UnionRaiderUnionRaiderPreset1* — 유니온 프리셋 5번 정보
  - (구조는 위의 `UnionRaiderUnionRaiderPreset1` 과 같음)

<a id="user_union_artifact"></a>
## 유니온 아티팩트 정보 조회 — `USER_UNION_ARTIFACT`

`GET https://open.api.nexon.com/maplestory/v1/user/union-artifact` · 응답: `schemas.union.UnionArtifact`

유니온 아티팩트 정보를 조회합니다. <br>2024년 01월 18일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.USER_UNION_ARTIFACT, api_key, ocid='<ocid>')  # → schemas.union.UnionArtifact
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/user/union-artifact?ocid=<ocid>"
```

### 응답 필드 (`UnionArtifact`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `union_artifact_effect` *UnionArtifactUnionArtifactEffect[]* — 아티팩트 효과 정보
  - `name` *string* — 아티팩트 효과 명
  - `level` *integer* — 아티팩트 효과 레벨
- `union_artifact_crystal` *UnionArtifactUnionArtifactCrystal[]* — 아티팩트 크리스탈 정보
  - `name` *string* — 아티팩트 크리스탈 명
  - `validity_flag` *string* — 능력치 유효 여부 (0:유효, 1:유효하지 않음)
  - `date_expire` *string* — 능력치 유효 기간 (expired:만료, null:무제한) (KST) (예: `2023-12-21T17:28+09:00`)
  - `level` *integer* — 아티팩트 크리스탈 등급
  - `crystal_option_name_1` *string* — 아티팩트 크리스탈 첫 번째 옵션 명
  - `crystal_option_name_2` *string* — 아티팩트 크리스탈 두 번째 옵션 명
  - `crystal_option_name_3` *string* — 아티팩트 크리스탈 세 번째 옵션 명
- `union_artifact_remain_ap` *integer* — 잔여 아티팩트 AP

<a id="user_union_champion"></a>
## 유니온 챔피언 정보 조회 — `USER_UNION_CHAMPION`

`GET https://open.api.nexon.com/maplestory/v1/user/union-champion` · 응답: `schemas.union.UnionChampion`

유니온 챔피언 정보를 조회합니다.
<br>2025년 02월 20일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.USER_UNION_CHAMPION, api_key, ocid='<ocid>')  # → schemas.union.UnionChampion
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/user/union-champion?ocid=<ocid>"
```

### 응답 필드 (`UnionChampion`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `union_champion` *UnionChampionUnionChampion[]* — 유니온 챔피언 정보
  - `champion_name` *string* — 유니온 챔피언 캐릭터 명
  - `champion_slot` *integer* — 유니온 챔피언 슬롯
  - `champion_grade` *string* — 유니온 챔피언 등급
  - `champion_class` *string* — 유니온 챔피언 캐릭터의 직업
  - `champion_badge_info` *UnionChampionUnionChampionChampionBadgeInfo[]* — 유니온 챔피언 휘장 정보
    - `stat` *string* — 유니온 챔피언 휘장 정보
- `champion_badge_total_info` *UnionChampionUnionChampionChampionBadgeInfo[]* — 챔피언 휘장 효과
  - (구조는 위의 `UnionChampionUnionChampionChampionBadgeInfo` 과 같음)
