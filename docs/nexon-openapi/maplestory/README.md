# Nexon Open API — 메이플스토리

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 출처: https://openapi.nexon.com/ko/game/maplestory/
- 스펙 받은 시각 (UTC): 2026-12-04T08:14:46+00:00
- 기본 주소: `https://open.api.nexon.com`
- 인증: 요청 헤더 `x-nxopen-api-key: <API Key>` (이 봇에서는 사용자에게 입력받은 Key 사용)

## 봇 코드에서 쓰는 법

```python
from maple_priest.nexon import endpoints, NexonAPIError

try:
    ocid = await bot.nexon.get_ocid(api_key, "캐릭터명")
    basic = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
    print(basic.character_level, basic.world_name)   # 타입이 있는 객체로 파싱됨
    print(basic.raw)                                  # 원본 응답 dict
except NexonAPIError as e:
    await interaction.followup.send(e.user_message)  # 사용자용 한국어 안내
```

- 인자 이름이 틀리거나 필수 인자가 빠지면 요청 전에 `TypeError` 가 납니다.
- 날짜 인자(`date`)에는 `"YYYY-MM-DD"` 문자열이나 `datetime.date` 를 넣을 수 있습니다.
- 응답에 없거나 null 인 값은 `None`, 목록은 빈 목록이 됩니다. 스펙에 없는 새 필드는 `raw` 에서 꺼냅니다.

## 분류

| 분류 | 문서 | 엔드포인트 수 | 원본 |
| --- | --- | --- | --- |
| 캐릭터 정보 조회 | [character.md](character.md) | 25 | [specs/character.yaml](specs/character.yaml) |
| 유니온 정보 조회 | [union.md](union.md) | 4 | [specs/union.yaml](specs/union.yaml) |
| 길드 정보 조회 | [guild.md](guild.md) | 2 | [specs/guild.yaml](specs/guild.yaml) |
| 확률 정보 조회 | [history.md](history.md) | 6 | [specs/history.yaml](specs/history.yaml) |
| 연무장 정보 조회 | [battle_practice.md](battle_practice.md) | 4 | [specs/battle_practice.yaml](specs/battle_practice.yaml) |
| 랭킹 정보 조회 | [ranking.md](ranking.md) | 6 | [specs/ranking.yaml](specs/ranking.yaml) |
| 스케줄러 정보 조회 | [scheduler.md](scheduler.md) | 1 | [specs/scheduler.yaml](specs/scheduler.yaml) |
| 공지 정보 조회 | [notice.md](notice.md) | 8 | [specs/notice.yaml](specs/notice.yaml) |

## 전체 엔드포인트

| 상수 | 요청 | 설명 |
| --- | --- | --- |
| [`CHARACTER_LIST`](character.md#character_list) | `GET /maplestory/v1/character/list` | 캐릭터 목록 조회 |
| [`USER_ACHIEVEMENT`](character.md#user_achievement) | `GET /maplestory/v1/user/achievement` | 업적 정보 조회 |
| [`ID`](character.md#id) | `GET /maplestory/v1/id` | 캐릭터 식별자(ocid) 조회 |
| [`CHARACTER_BASIC`](character.md#character_basic) | `GET /maplestory/v1/character/basic` | 기본 정보 조회 |
| [`CHARACTER_POPULARITY`](character.md#character_popularity) | `GET /maplestory/v1/character/popularity` | 인기도 정보 조회 |
| [`CHARACTER_STAT`](character.md#character_stat) | `GET /maplestory/v1/character/stat` | 종합 능력치 정보 조회 |
| [`CHARACTER_HYPER_STAT`](character.md#character_hyper_stat) | `GET /maplestory/v1/character/hyper-stat` | 하이퍼스탯 정보 조회 |
| [`CHARACTER_PROPENSITY`](character.md#character_propensity) | `GET /maplestory/v1/character/propensity` | 성향 정보 조회 |
| [`CHARACTER_ABILITY`](character.md#character_ability) | `GET /maplestory/v1/character/ability` | 어빌리티 정보 조회 |
| [`CHARACTER_ITEM_EQUIPMENT`](character.md#character_item_equipment) | `GET /maplestory/v1/character/item-equipment` | 장착 장비 정보 조회 (캐시 장비 제외) |
| [`CHARACTER_CASHITEM_EQUIPMENT`](character.md#character_cashitem_equipment) | `GET /maplestory/v1/character/cashitem-equipment` | 장착 캐시 장비 정보 조회 |
| [`CHARACTER_SYMBOL_EQUIPMENT`](character.md#character_symbol_equipment) | `GET /maplestory/v1/character/symbol-equipment` | 장착 심볼 정보 조회 |
| [`CHARACTER_SET_EFFECT`](character.md#character_set_effect) | `GET /maplestory/v1/character/set-effect` | 적용 세트 효과 정보 조회 |
| [`CHARACTER_BEAUTY_EQUIPMENT`](character.md#character_beauty_equipment) | `GET /maplestory/v1/character/beauty-equipment` | 장착 헤어, 성형, 피부 정보 조회 |
| [`CHARACTER_ANDROID_EQUIPMENT`](character.md#character_android_equipment) | `GET /maplestory/v1/character/android-equipment` | 장착 안드로이드 정보 조회 |
| [`CHARACTER_PET_EQUIPMENT`](character.md#character_pet_equipment) | `GET /maplestory/v1/character/pet-equipment` | 장착 펫 정보 조회 |
| [`CHARACTER_SKILL`](character.md#character_skill) | `GET /maplestory/v1/character/skill` | 스킬 정보 조회 |
| [`CHARACTER_LINK_SKILL`](character.md#character_link_skill) | `GET /maplestory/v1/character/link-skill` | 장착 링크 스킬 정보 조회 |
| [`CHARACTER_VMATRIX`](character.md#character_vmatrix) | `GET /maplestory/v1/character/vmatrix` | V매트릭스 정보 조회 |
| [`CHARACTER_HEXAMATRIX`](character.md#character_hexamatrix) | `GET /maplestory/v1/character/hexamatrix` | HEXA 코어 정보 조회 |
| [`CHARACTER_HEXAMATRIX_STAT`](character.md#character_hexamatrix_stat) | `GET /maplestory/v1/character/hexamatrix-stat` | HEXA 매트릭스 설정 HEXA 스탯 정보 조회 |
| [`CHARACTER_DOJANG`](character.md#character_dojang) | `GET /maplestory/v1/character/dojang` | 무릉도장 최고 기록 정보 조회 |
| [`CHARACTER_OTHER_STAT`](character.md#character_other_stat) | `GET /maplestory/v1/character/other-stat` | 기타 능력치 영향 요소 정보 조회 |
| [`CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT`](character.md#character_ring_exchange_skill_equipment) | `GET /maplestory/v1/character/ring-exchange-skill-equipment` | 링 익스체인지 스킬 등록 장비 조회 |
| [`CHARACTER_RING_RESERVE_SKILL_EQUIPMENT`](character.md#character_ring_reserve_skill_equipment) | `GET /maplestory/v1/character/ring-reserve-skill-equipment` | 예비 특수 반지 장착 정보 조회 |
| [`USER_UNION`](union.md#user_union) | `GET /maplestory/v1/user/union` | 유니온 정보 조회 |
| [`USER_UNION_RAIDER`](union.md#user_union_raider) | `GET /maplestory/v1/user/union-raider` | 유니온 공격대 정보 조회 |
| [`USER_UNION_ARTIFACT`](union.md#user_union_artifact) | `GET /maplestory/v1/user/union-artifact` | 유니온 아티팩트 정보 조회 |
| [`USER_UNION_CHAMPION`](union.md#user_union_champion) | `GET /maplestory/v1/user/union-champion` | 유니온 챔피언 정보 조회 |
| [`GUILD_ID`](guild.md#guild_id) | `GET /maplestory/v1/guild/id` | 길드 식별자(oguild_id) 정보 조회 |
| [`GUILD_BASIC`](guild.md#guild_basic) | `GET /maplestory/v1/guild/basic` | 기본 정보 조회 |
| [`LEGACY_OUID`](history.md#legacy_ouid) | `GET /maplestory/legacy/ouid` | 계정 식별자(ouid) 조회 (구 API KEY 사용) |
| [`OUID`](history.md#ouid) | `GET /maplestory/v1/ouid` | 계정 식별자(ouid) 조회 |
| [`HISTORY_STARFORCE`](history.md#history_starforce) | `GET /maplestory/v1/history/starforce` | 스타포스 강화 결과 조회 |
| [`HISTORY_POTENTIAL`](history.md#history_potential) | `GET /maplestory/v1/history/potential` | 잠재능력 재설정 이용 결과 조회 |
| [`HISTORY_CUBE`](history.md#history_cube) | `GET /maplestory/v1/history/cube` | 큐브 및 특수 재화 사용 결과 조회 |
| [`HISTORY_SOUL_POTENTIAL`](history.md#history_soul_potential) | `GET /maplestory/v1/history/soul-potential` | 소울 잠재능력 재설정 이용 결과 조회 |
| [`BATTLE_PRACTICE_REPLAY_ID`](battle_practice.md#battle_practice_replay_id) | `GET /maplestory/v1/battle-practice/replay-id` | 연무장 리플레이 식별자 조회 |
| [`BATTLE_PRACTICE_RESULT`](battle_practice.md#battle_practice_result) | `GET /maplestory/v1/battle-practice/result` | 연무장 측정 결과 정보 조회 |
| [`BATTLE_PRACTICE_SKILL_TIMELINE`](battle_practice.md#battle_practice_skill_timeline) | `GET /maplestory/v1/battle-practice/skill-timeline` | 연무장 스킬 사용 내역 조회 |
| [`BATTLE_PRACTICE_CHARACTER_INFO`](battle_practice.md#battle_practice_character_info) | `GET /maplestory/v1/battle-practice/character-info` | 연무장 입장 시 캐릭터 능력치 관련 정보 조회 |
| [`RANKING_OVERALL`](ranking.md#ranking_overall) | `GET /maplestory/v1/ranking/overall` | 종합 랭킹 정보 조회 |
| [`RANKING_UNION`](ranking.md#ranking_union) | `GET /maplestory/v1/ranking/union` | 유니온 랭킹 정보 조회 |
| [`RANKING_GUILD`](ranking.md#ranking_guild) | `GET /maplestory/v1/ranking/guild` | 길드 랭킹 정보 조회 |
| [`RANKING_DOJANG`](ranking.md#ranking_dojang) | `GET /maplestory/v1/ranking/dojang` | 무릉도장 랭킹 정보 조회 |
| [`RANKING_THESEED`](ranking.md#ranking_theseed) | `GET /maplestory/v1/ranking/theseed` | 더 시드 랭킹 정보 조회 |
| [`RANKING_ACHIEVEMENT`](ranking.md#ranking_achievement) | `GET /maplestory/v1/ranking/achievement` | 업적 랭킹 정보 조회 |
| [`SCHEDULER_CHARACTER_STATE`](scheduler.md#scheduler_character_state) | `GET /maplestory/v1/scheduler/character-state` | 캐릭터의 스케줄러 정보 조회 |
| [`NOTICE`](notice.md#notice) | `GET /maplestory/v1/notice` | 공지사항 목록 조회 |
| [`NOTICE_DETAIL`](notice.md#notice_detail) | `GET /maplestory/v1/notice/detail` | 공지사항 상세 조회 |
| [`NOTICE_UPDATE`](notice.md#notice_update) | `GET /maplestory/v1/notice-update` | 업데이트 목록 조회 |
| [`NOTICE_UPDATE_DETAIL`](notice.md#notice_update_detail) | `GET /maplestory/v1/notice-update/detail` | 업데이트 상세 조회 |
| [`NOTICE_EVENT`](notice.md#notice_event) | `GET /maplestory/v1/notice-event` | 진행 중 이벤트 목록 조회 |
| [`NOTICE_EVENT_DETAIL`](notice.md#notice_event_detail) | `GET /maplestory/v1/notice-event/detail` | 진행 중 이벤트 상세 조회 |
| [`NOTICE_CASHSHOP`](notice.md#notice_cashshop) | `GET /maplestory/v1/notice-cashshop` | 캐시샵 공지 목록 조회 |
| [`NOTICE_CASHSHOP_DETAIL`](notice.md#notice_cashshop_detail) | `GET /maplestory/v1/notice-cashshop/detail` | 캐시샵 공지 상세 조회 |

## 오류 코드

출처: https://openapi.nexon.com/ko/guide/request-api/

오류 응답 형식: `{"error": {"name": "OPENAPI00005", "message": "..."}}`

| 코드 | HTTP | 응답명 | 설명 | 봇 안내 문구 |
| --- | --- | --- | --- | --- |
| `OPENAPI00001` | 500 | Internal Server Error | 서버 내부 오류 | Nexon Open API 서버에 오류가 발생했습니다. 잠시 후 다시 시도하세요. |
| `OPENAPI00002` | 403 | Forbidden | 권한이 없는 경우 | 이 API Key로는 접근할 수 없습니다. Key의 권한을 확인하세요. |
| `OPENAPI00003` | 400 | Bad Request | 유효하지 않은 식별자 | 존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요. |
| `OPENAPI00004` | 400 | Bad Request | 파라미터 누락 또는 유효하지 않음 | 존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요. |
| `OPENAPI00005` | 400 | Bad Request | 유효하지 않은 API KEY | API Key가 올바르지 않습니다. Nexon Open API에서 발급받은 Key를 확인하세요. |
| `OPENAPI00006` | 400 | Bad Request | 유효하지 않은 게임 또는 API PATH | 잘못된 API 요청입니다. 관리자에게 문의하세요. |
| `OPENAPI00007` | 429 | Too Many Requests | API 호출량 초과 | API 호출이 너무 많습니다. 잠시 후 다시 시도하세요. |
| `OPENAPI00009` | 400 | Bad Request | 데이터 준비 중 | 데이터가 아직 준비되지 않았습니다. 잠시 후 다시 시도하세요. |
| `OPENAPI00010` | 400 | Bad Request | 게임 점검 중 | 게임 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요. |
| `OPENAPI00011` | 503 | Service Unavailable | API 점검 중 | Nexon Open API 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요. |

## 스펙 갱신

```bash
pip install -r requirements-dev.txt
python -m tools.nexon_spec            # 최신 스펙 내려받기 + 문서/코드 다시 생성
python -m tools.nexon_spec --offline  # 저장된 스펙으로 다시 생성만
```
