# 메이플스토리 공지 정보 조회

> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요.

- 원본 스펙: [specs/notice.yaml](specs/notice.yaml) (출처: https://openapi.nexon.com/static/api/maplestory/27_ko_script20251218035959.yaml)
- 응답 모델 코드: `maple_priest/nexon/schemas/notice.py`

## 공통 안내

- 공지 정보 API는 데이터 최신화(공지 내용 수정/ 업데이트 고려)를 위해 실시간 조회 또는 최소 일배치 작업을 권장합니다.
- 실시간으로 정보를 제공하지 않는 경우, 신규/수정 공지 내용이 반영되지 않을 수 있으니 서비스 이용 유저에게 홈페이지 공지 사항을 확인하라는 가이드를 제공해주세요.

## 목록

| 상수 | 요청 | 설명 | 응답 모델 |
| --- | --- | --- | --- |
| [`NOTICE`](#notice) | `GET /maplestory/v1/notice` | 공지사항 목록 조회 | `NoticeList` |
| [`NOTICE_DETAIL`](#notice_detail) | `GET /maplestory/v1/notice/detail` | 공지사항 상세 조회 | `NoticeDetail` |
| [`NOTICE_UPDATE`](#notice_update) | `GET /maplestory/v1/notice-update` | 업데이트 목록 조회 | `UpdateNoticeList` |
| [`NOTICE_UPDATE_DETAIL`](#notice_update_detail) | `GET /maplestory/v1/notice-update/detail` | 업데이트 상세 조회 | `UpdateNoticeDetail` |
| [`NOTICE_EVENT`](#notice_event) | `GET /maplestory/v1/notice-event` | 진행 중 이벤트 목록 조회 | `EventNoticeList` |
| [`NOTICE_EVENT_DETAIL`](#notice_event_detail) | `GET /maplestory/v1/notice-event/detail` | 진행 중 이벤트 상세 조회 | `EventNoticeDetail` |
| [`NOTICE_CASHSHOP`](#notice_cashshop) | `GET /maplestory/v1/notice-cashshop` | 캐시샵 공지 목록 조회 | `CashshopNoticeList` |
| [`NOTICE_CASHSHOP_DETAIL`](#notice_cashshop_detail) | `GET /maplestory/v1/notice-cashshop/detail` | 캐시샵 공지 상세 조회 | `CashshopNoticeDetail` |

<a id="notice"></a>
## 공지사항 목록 조회 — `NOTICE`

`GET https://open.api.nexon.com/maplestory/v1/notice` · 응답: `schemas.notice.NoticeList`

메이플스토리 공지사항에 최근 등록된 게시글 20개를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE, api_key)  # → schemas.notice.NoticeList
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice"
```

### 응답 필드 (`NoticeList`)

- `notice` *NoticeListNotice[]* — 공지 목록
  - `title` *string* — 공지 제목
  - `url` *string* — 공지 링크
  - `notice_id` *integer* — 공지 식별자
  - `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_detail"></a>
## 공지사항 상세 조회 — `NOTICE_DETAIL`

`GET https://open.api.nexon.com/maplestory/v1/notice/detail` · 응답: `schemas.notice.NoticeDetail`

메이플스토리 공지사항 게시글 세부 사항을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `notice_id` | `notice_id` | query | O | 공지 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_DETAIL, api_key, notice_id='<notice_id>')  # → schemas.notice.NoticeDetail
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice/detail?notice_id=<notice_id>"
```

### 응답 필드 (`NoticeDetail`)

- `title` *string* — 공지 제목
- `url` *string* — 공지 링크
- `contents` *string* — 공지 본문
- `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_update"></a>
## 업데이트 목록 조회 — `NOTICE_UPDATE`

`GET https://open.api.nexon.com/maplestory/v1/notice-update` · 응답: `schemas.notice.UpdateNoticeList`

메이플스토리 업데이트에 최근 등록된 게시글 20개를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_UPDATE, api_key)  # → schemas.notice.UpdateNoticeList
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-update"
```

### 응답 필드 (`UpdateNoticeList`)

- `update_notice` *NoticeListNotice[]* — 공지 목록
  - `title` *string* — 공지 제목
  - `url` *string* — 공지 링크
  - `notice_id` *integer* — 공지 식별자
  - `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_update_detail"></a>
## 업데이트 상세 조회 — `NOTICE_UPDATE_DETAIL`

`GET https://open.api.nexon.com/maplestory/v1/notice-update/detail` · 응답: `schemas.notice.UpdateNoticeDetail`

메이플스토리 업데이트 게시글 세부 사항을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `notice_id` | `notice_id` | query | O | 공지 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_UPDATE_DETAIL, api_key, notice_id='<notice_id>')  # → schemas.notice.UpdateNoticeDetail
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-update/detail?notice_id=<notice_id>"
```

### 응답 필드 (`UpdateNoticeDetail`)

- `title` *string* — 공지 제목
- `url` *string* — 공지 링크
- `contents` *string* — 공지 본문
- `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_event"></a>
## 진행 중 이벤트 목록 조회 — `NOTICE_EVENT`

`GET https://open.api.nexon.com/maplestory/v1/notice-event` · 응답: `schemas.notice.EventNoticeList`

메이플스토리 진행 중 이벤트에 최근 등록된 공지사항 20개를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_EVENT, api_key)  # → schemas.notice.EventNoticeList
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-event"
```

### 응답 필드 (`EventNoticeList`)

- `event_notice` *EventNoticeListEventNotice[]* — 공지 목록
  - `title` *string* — 공지 제목
  - `url` *string* — 공지 링크
  - `notice_id` *integer* — 공지 식별자
  - `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)
  - `date_event_start` *string* — 이벤트 시작일(시) (KST) (예: `2023-12-21T00:00+09:00`)
  - `date_event_end` *string* — 이벤트 종료일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_event_detail"></a>
## 진행 중 이벤트 상세 조회 — `NOTICE_EVENT_DETAIL`

`GET https://open.api.nexon.com/maplestory/v1/notice-event/detail` · 응답: `schemas.notice.EventNoticeDetail`

메이플스토리 진행 중 이벤트 게시글 세부 사항을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `notice_id` | `notice_id` | query | O | 공지 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_EVENT_DETAIL, api_key, notice_id='<notice_id>')  # → schemas.notice.EventNoticeDetail
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-event/detail?notice_id=<notice_id>"
```

### 응답 필드 (`EventNoticeDetail`)

- `title` *string* — 공지 제목
- `url` *string* — 공지 링크
- `contents` *string* — 공지 본문
- `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)
- `date_event_start` *string* — 이벤트 시작일(시) (KST) (예: `2023-12-21T00:00+09:00`)
- `date_event_end` *string* — 이벤트 종료일(시) (KST) (예: `2023-12-21T00:00+09:00`)

<a id="notice_cashshop"></a>
## 캐시샵 공지 목록 조회 — `NOTICE_CASHSHOP`

`GET https://open.api.nexon.com/maplestory/v1/notice-cashshop` · 응답: `schemas.notice.CashshopNoticeList`

메이플스토리 캐시샵 공지에 최근 등록된 공지사항 20개를 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_CASHSHOP, api_key)  # → schemas.notice.CashshopNoticeList
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-cashshop"
```

### 응답 필드 (`CashshopNoticeList`)

- `cashshop_notice` *CashshopNoticeListCashshopNotice[]* — 공지 목록
  - `title` *string* — 공지 제목
  - `url` *string* — 공지 링크
  - `notice_id` *integer* — 공지 식별자
  - `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)
  - `date_sale_start` *string* — 판매 시작일(시) (KST) (예: `2023-12-21T00:00+09:00`)
  - `date_sale_end` *string* — 판매 종료일(시) (KST) (예: `2023-12-21T00:00+09:00`)
  - `ongoing_flag` *string* — 상시 판매 여부 (true - 상시)

<a id="notice_cashshop_detail"></a>
## 캐시샵 공지 상세 조회 — `NOTICE_CASHSHOP_DETAIL`

`GET https://open.api.nexon.com/maplestory/v1/notice-cashshop/detail` · 응답: `schemas.notice.CashshopNoticeDetail`

메이플스토리 캐시샵 공지 게시글 세부 사항을 조회합니다.

### 파라미터

| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |
| --- | --- | --- | --- | --- |
| (api_key) | `x-nxopen-api-key` | header | O | API Key |
| `notice_id` | `notice_id` | query | O | 공지 식별자 |

### 요청 예시

```python
from maple_priest.nexon import endpoints
result = await bot.nexon.get(endpoints.NOTICE_CASHSHOP_DETAIL, api_key, notice_id='<notice_id>')  # → schemas.notice.CashshopNoticeDetail
```

```bash
curl -H "x-nxopen-api-key: $NEXON_API_KEY" "https://open.api.nexon.com/maplestory/v1/notice-cashshop/detail?notice_id=<notice_id>"
```

### 응답 필드 (`CashshopNoticeDetail`)

- `title` *string* — 공지 제목
- `url` *string* — 공지 링크
- `contents` *string* — 공지 본문
- `date` *string* — 공지 등록일(시) (KST) (예: `2023-12-21T00:00+09:00`)
- `date_sale_start` *string* — 판매 시작일(시) (KST) (예: `2023-12-21T00:00+09:00`)
- `date_sale_end` *string* — 판매 종료일(시) (KST) (예: `2023-12-21T00:00+09:00`)
- `ongoing_flag` *string* — 상시 판매 여부 (true - 상시)
