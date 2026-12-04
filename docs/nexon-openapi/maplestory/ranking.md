# 메이플스토리 랭킹 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/ranking.yaml](specs/ranking.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/18_ko_script20261022021131.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/ranking.py`

## 공통 안내

- 2023년 12월 22일 데이터부터 조회할 수 있습니다.
- 오늘의 랭킹 정보는 오전 9시 30분 경부터 조회가 가능합니다. 상황에 따라 시간이 더 소요될 수 있습니다.
- 게임 콘텐츠 변경으로 ocid가 변경될 수 있습니다. ocid 기반 서비스 갱신 시 유의해 주시길 바랍니다. 
- 해당 API는 메이플스토리 한국의 데이터가 제공됩니다.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`RANKING_OVERALL`](#ranking_overall) | `GET /maplestory/v1/ranking/overall` | 종합 랭킹 정보 조회 | `OverallRanking` |
| [`RANKING_UNION`](#ranking_union) | `GET /maplestory/v1/ranking/union` | 유니온 랭킹 정보 조회 | `UnionRanking` |
| [`RANKING_GUILD`](#ranking_guild) | `GET /maplestory/v1/ranking/guild` | 길드 랭킹 정보 조회 | `GuildRanking` |
| [`RANKING_DOJANG`](#ranking_dojang) | `GET /maplestory/v1/ranking/dojang` | 무릉도장 랭킹 정보 조회 | `DojangRanking` |
| [`RANKING_THESEED`](#ranking_theseed) | `GET /maplestory/v1/ranking/theseed` | 더 시드 랭킹 정보 조회 | `TheSeedRanking` |
| [`RANKING_ACHIEVEMENT`](#ranking_achievement) | `GET /maplestory/v1/ranking/achievement` | 업적 랭킹 정보 조회 | `AchievementRanking` |

<a id="ranking_overall"></a>
## 종합 랭킹 정보 조회 — `RANKING_OVERALL`

`GET https://open.api.nexon.com/maplestory/v1/ranking/overall` · 응답: `schemas.ranking.OverallRanking`

종합 랭킹 정보를 조회합니다.<br> - 종합 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `world_name` | `world_name` | query |  | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스`, `챌린저스` 외 3개 |
| `world_type` | `world_type` | query |  | 월드 타입 (0:일반, 1:에오스,핼리오스) (기본 값은 0이며, world_name 입력 시 미 반영) |
| `class_` | `class` | query |  | 직업 및 전직<br>허용 값: `초보자-전체 전직`, `전사-전체 전직`, `전사-검사`, `전사-파이터`, `전사-페이지`, `전사-스피어맨`, `전사-크루세이더`, `전사-나이트`, `전사-버서커`, `전사-히어로`, `전사-팔라딘`, `전사-다크나이트`, `마법사-전체 전직`, `마법사-매지션`, `마법사-위자드(불,독)` 외 83개 |
| `ocid` | `ocid` | query |  | 캐릭터 식별자 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_OVERALL, api_key, date='2026-01-01')  # → schemas.ranking.OverallRanking
# 선택 인자: world_name, world_type, class_, ocid, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/overall?date=2026-01-01"
```

### 응답 필드 (`OverallRanking`)

- `ranking` *OverallRankingRanking[]* — 종합 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 종합 랭킹 순위
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `class_name` *string* — 직업 명
  - `sub_class_name` *string* — 전직 직업 명
  - `character_level` *integer* — 캐릭터 레벨
  - `character_exp` *integer* — 캐릭터 경험치
  - `character_popularity` *integer* — 캐릭터 인기도
  - `character_guildname` *string* — 길드 명

<a id="ranking_union"></a>
## 유니온 랭킹 정보 조회 — `RANKING_UNION`

`GET https://open.api.nexon.com/maplestory/v1/ranking/union` · 응답: `schemas.ranking.UnionRanking`

유니온 랭킹 정보를 조회합니다.<br> - 유니온 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `world_name` | `world_name` | query |  | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스` |
| `ocid` | `ocid` | query |  | 캐릭터 식별자 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_UNION, api_key, date='2026-01-01')  # → schemas.ranking.UnionRanking
# 선택 인자: world_name, ocid, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/union?date=2026-01-01"
```

### 응답 필드 (`UnionRanking`)

- `ranking` *UnionRankingRanking[]* — 유니온 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 유니온 랭킹 순위
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `class_name` *string* — 직업 명
  - `sub_class_name` *string* — 전직 직업 명
  - `union_level` *integer* — 유니온 레벨
  - `union_power` *integer* — 유니온 파워

<a id="ranking_guild"></a>
## 길드 랭킹 정보 조회 — `RANKING_GUILD`

`GET https://open.api.nexon.com/maplestory/v1/ranking/guild` · 응답: `schemas.ranking.GuildRanking`

길드 랭킹 정보를 조회합니다.<br> - 길드 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `world_name` | `world_name` | query |  | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스`, `챌린저스` 외 3개 |
| `ranking_type` | `ranking_type` | query | O | 랭킹 타입 (0:주간 명성치, 1:플래그 레이스, 2:지하 수로) |
| `guild_name` | `guild_name` | query |  | 길드 명 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_GUILD, api_key, date='2026-01-01', ranking_type='<ranking_type>')  # → schemas.ranking.GuildRanking
# 선택 인자: world_name, guild_name, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/guild?date=2026-01-01&ranking_type=<ranking_type>"
```

### 응답 필드 (`GuildRanking`)

- `ranking` *GuildRankingRanking[]* — 길드 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 길드 랭킹 순위
  - `guild_name` *string* — 길드 명
  - `world_name` *string* — 월드 명
  - `guild_level` *integer* — 길드 레벨
  - `guild_master_name` *string* — 길드 마스터 캐릭터 명
  - `guild_mark` *string* — 길드 마크
  - `guild_point` *integer* — 길드 포인트

<a id="ranking_dojang"></a>
## 무릉도장 랭킹 정보 조회 — `RANKING_DOJANG`

`GET https://open.api.nexon.com/maplestory/v1/ranking/dojang` · 응답: `schemas.ranking.DojangRanking`

무릉도장 랭킹 정보를 조회합니다.<br> - 무릉도장 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `world_name` | `world_name` | query |  | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스`, `챌린저스` 외 3개 |
| `difficulty` | `difficulty` | query | O | 구간 (0:일반, 1:통달) |
| `class_` | `class` | query |  | 직업 및 전직<br>허용 값: `초보자-전체 전직`, `전사-전체 전직`, `전사-검사`, `전사-파이터`, `전사-페이지`, `전사-스피어맨`, `전사-크루세이더`, `전사-나이트`, `전사-버서커`, `전사-히어로`, `전사-팔라딘`, `전사-다크나이트`, `마법사-전체 전직`, `마법사-매지션`, `마법사-위자드(불,독)` 외 83개 |
| `ocid` | `ocid` | query |  | 캐릭터 식별자 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_DOJANG, api_key, date='2026-01-01', difficulty='<difficulty>')  # → schemas.ranking.DojangRanking
# 선택 인자: world_name, class_, ocid, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/dojang?date=2026-01-01&difficulty=<difficulty>"
```

### 응답 필드 (`DojangRanking`)

- `ranking` *DojangRankingRanking[]* — 무릉도장 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 무릉도장 랭킹 순위
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `class_name` *string* — 직업 명
  - `sub_class_name` *string* — 전직 직업 명
  - `character_level` *integer* — 캐릭터 레벨
  - `dojang_floor` *integer* — 무릉도장 구간
  - `dojang_time_record` *integer* — 무릉도장 클리어 시간 기록 (초 단위)

<a id="ranking_theseed"></a>
## 더 시드 랭킹 정보 조회 — `RANKING_THESEED`

`GET https://open.api.nexon.com/maplestory/v1/ranking/theseed` · 응답: `schemas.ranking.TheSeedRanking`

더 시드 랭킹 정보를 조회합니다.<br> - 더 시드 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `world_name` | `world_name` | query |  | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스`, `챌린저스` 외 3개 |
| `ocid` | `ocid` | query |  | 캐릭터 식별자 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_THESEED, api_key, date='2026-01-01')  # → schemas.ranking.TheSeedRanking
# 선택 인자: world_name, ocid, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/theseed?date=2026-01-01"
```

### 응답 필드 (`TheSeedRanking`)

- `ranking` *TheSeedRankingRanking[]* — 더 시드 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 더 시드 랭킹 순위
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `class_name` *string* — 직업 명
  - `sub_class_name` *string* — 전직 직업 명
  - `character_level` *integer* — 캐릭터 레벨
  - `theseed_floor` *integer* — 더 시드 도달 층
  - `theseed_time_record` *integer* — 더 시드 클리어 시간 기록 (초 단위)

<a id="ranking_achievement"></a>
## 업적 랭킹 정보 조회 — `RANKING_ACHIEVEMENT`

`GET https://open.api.nexon.com/maplestory/v1/ranking/achievement` · 응답: `schemas.ranking.AchievementRanking`

업적 랭킹 정보를 조회합니다.<br> - 업적 랭킹 정보는 최근 2년 데이터만 조회 가능합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `date` | `date` | query | O | 조회 기준일 (KST) |
| `ocid` | `ocid` | query |  | 캐릭터 식별자 |
| `page` | `page` | query |  | 페이지 번호 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.RANKING_ACHIEVEMENT, api_key, date='2026-01-01')  # → schemas.ranking.AchievementRanking
# 선택 인자: ocid, page
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/ranking/achievement?date=2026-01-01"
```

### 응답 필드 (`AchievementRanking`)

- `ranking` *AchievementRankingRanking[]* — 업적 랭킹 정보
  - `date` *string* — 랭킹 업데이트 일자 (KST) (예: `2023-12-22`)
  - `ranking` *integer* — 업적 랭킹 순위
  - `character_name` *string* — 캐릭터 명
  - `world_name` *string* — 월드 명
  - `class_name` *string* — 직업 명
  - `sub_class_name` *string* — 전직 직업 명
  - `trophy_grade` *string* — 업적 등급
  - `trophy_score` *integer* — 업적 점수
