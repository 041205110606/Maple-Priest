# 메이플스토리 길드 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/guild.yaml](specs/guild.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/16_ko_script20260723040144.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/guild.py`

## 공통 안내

- 메이플스토리 게임 데이터는 평균 15분 후 확인 가능합니다.
- 과거 데이터는 원하는 일자를 입력해 조회할 수 있으며, 전일 데이터는 다음날 오전 2시부터 확인할 수 있습니다. (12월 22일 데이터 조회 시, 22일 00시부터 23일 00시 사이 데이터가 조회 됩니다.)
- 게임 콘텐츠 변경으로 ocid가 변경될 수 있습니다. ocid 기반 서비스 갱신 시 유의해 주시길 바랍니다.
- 해당 API는 메이플스토리 한국의 데이터가 제공됩니다.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`GUILD_ID`](#guild_id) | `GET /maplestory/v1/guild/id` | 길드 식별자(oguild_id) 정보 조회 | `Guild` |
| [`GUILD_BASIC`](#guild_basic) | `GET /maplestory/v1/guild/basic` | 기본 정보 조회 | `GuildBasic` |

<a id="guild_id"></a>
## 길드 식별자(oguild_id) 정보 조회 — `GUILD_ID`

`GET https://open.api.nexon.com/maplestory/v1/guild/id` · 응답: `schemas.guild.Guild`

길드 식별자(oguild_id) 정보를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `guild_name` | `guild_name` | query | O | 길드 명 |
| `world_name` | `world_name` | query | O | 월드 명<br>- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 헬리오스로 갱신 부탁드립니다.<br>허용 값: `스카니아`, `베라`, `루나`, `제니스`, `크로아`, `유니온`, `엘리시움`, `이노시스`, `레드`, `오로라`, `아케인`, `노바`, `에오스`, `핼리오스`, `챌린저스` 외 3개 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.GUILD_ID, api_key, guild_name='길드명', world_name='스카니아')  # → schemas.guild.Guild
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/guild/id?guild_name=길드명&world_name=스카니아"
```

### 응답 필드 (`Guild`)

- `oguild_id` *string* — 길드 식별자

<a id="guild_basic"></a>
## 기본 정보 조회 — `GUILD_BASIC`

`GET https://open.api.nexon.com/maplestory/v1/guild/basic` · 응답: `schemas.guild.GuildBasic`

기본 정보를 조회합니다. <br>2023년 12월 21일 데이터부터 조회할 수 있습니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `oguild_id` | `oguild_id` | query | O | 길드 식별자 |
| `date` | `date` | query |  | 조회 기준일 (KST, YYYY-MM-DD) |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.GUILD_BASIC, api_key, oguild_id='<oguild_id>')  # → schemas.guild.GuildBasic
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/guild/basic?oguild_id=<oguild_id>"
```

### 응답 필드 (`GuildBasic`)

- `date` *string* — 조회 기준일 (KST, 일 단위 데이터로 시, 분은 일괄 0으로 표기) (예: `2023-12-21T00:00+09:00`)
- `world_name` *string* — 월드 명
- `guild_name` *string* — 길드 명
- `guild_level` *integer* — 길드 레벨
- `guild_fame` *integer* — 길드 명성치
- `guild_point` *integer* — 길드 포인트(GP)
- `guild_master_name` *string* — 길드 마스터 캐릭터 명
- `guild_member_count` *integer* — 길드 캐릭터 전체 수
- `guild_user_count` *integer* — 길드원 수
- `guild_member` *string[]* — 길드원 목록
- `guild_skill` *GuildBasicGuildSkill[]* — 길드 스킬 목록
  - `skill_name` *string* — 스킬 명
  - `skill_description` *string* — 스킬 설명
  - `skill_level` *integer* — 스킬 레벨
  - `skill_effect` *string* — 스킬 레벨 별 효과
  - `skill_icon` *string* — 스킬 아이콘
- `guild_noblesse_skill` *GuildBasicGuildSkill[]* — 노블레스 스킬 목록
  - (구조는 위의 `GuildBasicGuildSkill` 과 같음)
