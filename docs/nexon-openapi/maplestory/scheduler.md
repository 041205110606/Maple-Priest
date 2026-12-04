# 메이플스토리 스케줄러 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/scheduler.yaml](specs/scheduler.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/62_ko_script20260821005015.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/scheduler.py`

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`SCHEDULER_CHARACTER_STATE`](#scheduler_character_state) | `GET /maplestory/v1/scheduler/character-state` | 캐릭터의 스케줄러 정보 조회 | `CharacterStateResponse` |

<a id="scheduler_character_state"></a>
## 캐릭터의 스케줄러 정보 조회 — `SCHEDULER_CHARACTER_STATE`

`GET https://open.api.nexon.com/maplestory/v1/scheduler/character-state` · 응답: `schemas.scheduler.CharacterStateResponse`

캐릭터에 대한 스케줄러의 수행 현황 정보를 조회하는 API입니다.<br> - 스케줄러 정보는 실시간 조회 및 이전 일자 조회가 가능하며, 조회 요청일 기준 최대 14일 전까지의 데이터만 조회 가능합니다.<br> - 스케줄러 정보 중 길드 콘텐츠, 에픽던전, 무릉도장, 보스 콘텐츠 관련 정보는 각 콘텐츠의 완료 시에 갱신되며, 그 외 콘텐츠 및 퀘스트 관련 정보는 캐릭터가 접속 중 및 접속 종료 시 갱신됩니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `ocid` | `ocid` | query | O | 캐릭터 식별자<br> 자신의 계정에 속한 캐릭터만 조회가 가능합니다. |
| `date` | `date` | query |  | 조회 기준일 (YYYY-MM-DD), 미입력 시 오늘 날짜<br>캐릭터가 해당 기준일에 접속하지 않은 경우, 응답 결과가 없을 수 있음 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.SCHEDULER_CHARACTER_STATE, api_key, ocid='<ocid>')  # → schemas.scheduler.CharacterStateResponse
# 선택 인자: date
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/scheduler/character-state?ocid=<ocid>"
```

### 응답 필드 (`CharacterStateResponse`)

- `date` *string* — 조회 기준일 (YYYY-MM-DD)
- `character_name` *string* — 캐릭터 명
- `world_name` *string* — 월드 명
- `character_level` *integer* — 캐릭터 레벨
- `character_class` *string* — 캐릭터 직업
- `daily_contents` *CharacterStateResponseDailyContents[]* — 일일 콘텐츠 정보
  - `content_name` *string* — 콘텐츠/퀘스트 명
  - `type` *string* — 타입 ('contents', 'quest')
  - `registration_flag` *string* — 인게임 스케줄러 등록 여부 (true/false)
  - `now_count` *integer* — 현재 완료 횟수/점수
  - `max_count` *integer* — 최대 완료 가능 횟수/점수
  - `quest_state` *string* — 퀘스트인 경우 진행 상태 ("0":기타, "1":진행 중, "2":완료)
- `weekly_contents` *CharacterStateResponseDailyContents[]* — 주간 콘텐츠 정보
  - (구조는 위의 `CharacterStateResponseDailyContents` 과 같음)
- `boss_contents` *CharacterStateResponseBossContents[]* — 보스 콘텐츠 정보
  - `content_name` *string* — 보스 명
  - `difficulty` *string* — 보스 난이도
  - `cycle` *string* — 보스 초기화 주기
  - `list_order_no` *integer* — 리스트 순서
  - `registration_flag` *string* — 인게임 스케줄러 등록 여부 (true/false)
  - `complete_flag` *string* — 완료 여부 (true/false)
- `weekly_boss_clear_count` *integer* — 주간 보스 처치 완료 횟수
- `weekly_boss_clear_limit_count` *integer* — 주간 보스 처치 제한 횟수
