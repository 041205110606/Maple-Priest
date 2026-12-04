# Maple-Priest

[Nexon Open API](https://open.api.nexon.com)를 활용해 메이플스토리 캐릭터 정보를 기록하는 디스코드 봇입니다.

## 기능

### 시간대별 프로필 사진 자동 변경

한국 시간(KST) 기준으로 봇 프로필 사진이 자동으로 바뀝니다. 사진은 `assets/avatars/`에 있습니다.

| 시간 | 사진 |
| --- | --- |
| 평일 06:00 ~ 09:00 | 3번 (빨강) |
| 평일 09:00 ~ 18:00 | 2번 (파랑) |
| 평일 18:00 ~ 21:00 | 4번 (검정) |
| 평일 21:00 ~ 다음 날 06:00, 주말 | 1번 (초록) |

마지막으로 적용한 사진 번호는 `data/avatar_state.json`에 저장되어, 봇을 재시작해도 같은 사진을 다시 올리지 않습니다.

### 캐릭터 등록

1. **로비** 채널(`LOBBY_CHANNEL_ID`)에 안내 임베드와 하단의 **캐릭터 등록** 버튼이 있는 메시지를 **하나만 계속 유지**합니다. 봇이 켜질 때 확인해서, 안내 문구가 바뀌었으면 다시 올리지 않고 임베드만 수정하고, 메시지가 없을 때만 새로 올립니다.
2. 사용자가 버튼을 누르면 입력 창이 열리고, **캐릭터명**과 **Nexon Open API Key**를 입력합니다. 버튼은 관리자가 아니어도 누구나 누를 수 있습니다.
3. 봇이 Nexon Open API로 캐릭터를 찾습니다.
   - 없는 캐릭터면 "존재하지 않는 캐릭터입니다"라고 안내합니다. Key가 틀려도 안내합니다.
   - 이미 등록된 캐릭터면 본인이 등록한 경우 "이미 등록한 캐릭터입니다"와 기존 채널을, 다른 사람이 등록한 경우 "이미 다른 사용자가 등록한 캐릭터입니다"를 안내합니다. **캐릭터 하나는 서버에서 한 사람만 등록할 수 있습니다.**
4. 찾은 캐릭터의 정보(이미지, 월드, 직업, 레벨, 길드)를 본인에게만 보여 주고 (캐릭터 이미지는 둘레의 빈 공간을 잘라내고 3배 확대해 크게 보여 줌) **맞아요 / 아니에요**로 확인합니다. 3분 안에 누르지 않으면 취소됩니다.
5. **맞아요**를 누르면 그 사용자만 볼 수 있는 공간을 만듭니다.
   - 카테고리: `서버이름-캐릭터명` (서버 별명 → 디스코드 표시 이름 → 아이디 순으로 사용)
   - 첫 채널: `캐릭터-정보` ("캐릭터 정보". 텍스트 채널 이름에는 공백을 쓸 수 없어 Discord가 `-`로 바꿉니다). 첫 메시지로 캐릭터 정보를 올립니다.
   - 서버 관리자는 Discord 규칙상 모든 채널을 볼 수 있습니다.
   - 한 사람이 여러 캐릭터를 등록할 수 있습니다.
6. **이름 규칙 소급 적용**: 봇이 켜질 때와 그 뒤 1시간마다 등록된 모든 캐릭터의 카테고리/채널 이름을 확인해, 규칙과 다르면 고칩니다. 사용자가 서버 별명을 바꾸면 1시간 안에 카테고리 이름도 바뀝니다. 등록한 사람이 서버를 나갔거나 카테고리/채널이 지워졌으면 건너뛰고 로그만 남깁니다.

등록 정보(캐릭터명, ocid, API Key, 카테고리/채널 ID)는 `data/maple_priest.db`(SQLite)에 저장됩니다. **API Key가 암호화되지 않은 채 저장되므로**, `data/` 폴더는 다른 사람과 공유하지 마세요.

### 사용 방법 안내

**사용방법** 채널(`USAGE_CHANNEL_ID`)에 봇 사용 방법 안내 메시지를 **하나만 계속 유지**합니다. 기능이 추가되거나 바뀌면 `maple_priest/features/usage_guide/content.py` 를 고치고, 봇이 켜질 때 다시 올리지 않고 임베드만 수정합니다.

### 명령어

| 명령어 | 설명 | 권한 |
| --- | --- | --- |
| `/프로필 사진변경 이미지:<파일>` | 봇의 프로필 사진을 변경합니다 (PNG, JPG, GIF, WEBP / 최대 8MB). 다음 시간대가 시작될 때까지 유지됩니다 | 관리자 |
| `/프로필 사진초기화` | 지금 시간대의 일정 사진으로 되돌립니다 | 관리자 |

**모든 슬래시 명령어는 서버 관리자(관리자 권한 보유자)만 사용할 수 있습니다.** 관리자가 아니면 명령어 목록에도 보이지 않고, 실행하려 해도 거절됩니다. DM에서는 사용할 수 없습니다. Discord는 프로필 사진 변경 횟수를 짧은 시간 안에 제한하므로, 연속으로 바꾸면 잠시 기다려야 할 수 있습니다.

## 폴더 구조

```
maple_priest/                # 봇 소스 코드
├── __main__.py              # 실행 진입점 (python -m maple_priest)
├── core/                    # 봇 공통 기반
│   ├── bot.py               #   봇 본체, 불러올 기능 목록
│   ├── config.py            #   환경 변수 읽기
│   ├── checks.py            #   명령어 권한 검사 (관리자 여부)
│   ├── single_message.py    #   채널에 봇 메시지 하나만 유지 (로비, 사용 방법)
│   ├── paths.py             #   공통 경로 (assets/, data/)
│   ├── style.py             #   임베드 색 (주황버섯 갓 색)
│   └── tree.py              #   모든 명령어에 관리자 검사 적용
├── nexon/                   # Nexon Open API 호출
│   ├── client.py            #   API 클라이언트: get(엔드포인트, Key, **인자) → 응답 모델
│   ├── endpoints.py         #   메이플스토리 엔드포인트 56개 (자동 생성)
│   ├── schemas/             #   응답 모델 (자동 생성, 분류별) + _base.py 파싱 규칙
│   ├── spec.py              #   엔드포인트/파라미터 정의 형식, 인자 검사
│   └── errors.py            #   오류 코드표, 사용자 안내 문구
├── media/                   # 이미지 가공
│   └── character_image.py   #   캐릭터 이미지 내려받기, 빈 공간 자르고 3배 확대
├── storage/                 # 데이터 저장 (SQLite)
│   ├── database.py          #   DB 연결, 테이블 정의
│   └── characters.py        #   등록 캐릭터 저장/조회
└── features/                # 기능 (기능 하나당 폴더 하나)
    ├── profile/             #   프로필 사진 기능
    │   ├── commands.py      #     슬래시 명령어
    │   ├── scheduler.py     #     시간대별 자동 변경 작업
    │   ├── schedule.py      #     시간대별 사진 일정
    │   └── state.py         #     마지막 적용 사진 기록
    ├── character_register/  #   캐릭터 등록 기능
    │   ├── listeners.py     #     봇 시작 시 로비 안내 메시지 확인
    │   ├── lobby.py         #     로비 안내 메시지 유지 (임베드만 수정)
    │   ├── registration.py  #     등록 처리 (중복 확인, 공간 생성, 저장)
    │   ├── naming.py        #     카테고리/채널 이름 규칙
    │   ├── channels.py      #     전용 카테고리/채널 생성
    │   ├── sync.py          #     기존 카테고리/채널에 이름 규칙 소급 적용
    │   ├── sync_task.py     #     봇 시작 시 + 1시간마다 sync 실행
    │   └── ui/              #     화면
    │       ├── guide.py     #       로비 안내 임베드, 등록 버튼
    │       ├── form.py      #       캐릭터명/API Key 입력 창
    │       ├── confirm.py   #       "이 캐릭터가 맞나요?" 확인 메시지
    │       └── embeds.py    #       캐릭터 정보 임베드
    └── usage_guide/         #   사용 방법 안내
        ├── content.py       #     안내 내용 (기능이 바뀌면 여기를 고침)
        └── listeners.py     #     봇 시작 시 안내 메시지 확인
assets/                      # 정적 리소스
└── avatars/                 #   프로필 사진 이미지
docs/nexon-openapi/maplestory/  # 넥슨 API 문서 (자동 생성) + specs/ 원본 YAML
tools/nexon_spec/            # 스펙 내려받기 + 문서/코드 생성기 (개발용)
tests/                       # 테스트 (python -m pytest)
data/                        # 실행 중 생기는 데이터 (Git에 올리지 않음)
```

새 기능은 `maple_priest/features/<기능명>/`에 만들고 `core/bot.py`의 `EXTENSIONS`에 추가합니다.

## Nexon Open API

메이플스토리 API 전체(엔드포인트 56개)의 요청 방법과 응답 구조가 [`docs/nexon-openapi/maplestory/`](docs/nexon-openapi/maplestory/README.md)에 정리되어 있습니다. 코드에서는 엔드포인트 상수로 부르고, 응답은 타입이 있는 객체로 받습니다.

```python
from maple_priest.nexon import endpoints

basic = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
basic.character_level  # 275
```

넥슨이 API를 바꾸면 아래 명령으로 스펙을 다시 받고 문서와 코드를 다시 만듭니다. `endpoints.py`, `schemas/` 아래 생성 파일, `docs/nexon-openapi/` 는 직접 고치지 않습니다.

```bash
pip install -r requirements-dev.txt
python -m tools.nexon_spec
python -m pytest
```

## 실행 방법

Python 3.10 이상이 필요합니다.

**Windows:** `run.bat`을 더블클릭합니다.
1. 처음 실행하면 `.env` 파일이 만들어지고 메모장이 열립니다. `DISCORD_TOKEN=` 뒤에 봇 토큰을 넣고 저장하세요.
2. `run.bat`을 다시 실행하면 필요한 패키지를 설치하고 봇이 켜집니다. 창을 닫으면 봇이 꺼집니다.

**macOS / Linux:** `./run.sh`를 실행합니다 (처음 실행 시 만들어진 `.env`에 토큰을 넣고 다시 실행).

직접 실행하려면:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # DISCORD_TOKEN 입력
python -m maple_priest
```

### 환경 변수 (`.env`)

| 이름 | 필수 | 설명 |
| --- | --- | --- |
| `DISCORD_TOKEN` | O | Discord 개발자 포털에서 발급한 봇 토큰 |
| `GUILD_ID` | X | 봇 전용 서버 ID (기본값: 메이플 키우기 `1578286451563565066`). 설정하면 슬래시 명령어를 그 서버에만 등록하고 전역 명령어는 지웁니다 |
| `USAGE_CHANNEL_ID` | X | 사용 방법 안내 메시지를 둘 채널 ID (기본값: 사용방법 `1578305194884861962`). 비우면 안내를 올리지 않습니다 |
| `LOBBY_CHANNEL_ID` | X | 캐릭터 등록 안내 메시지를 둘 채널 ID (기본값: 로비 `1578286530013691945`). 비우면 안내 메시지를 올리지 않습니다 |

## 예정 사항

- Nexon Open API(`https://open.api.nexon.com`)로 캐릭터 정보 조회 및 기록 (캐릭터 카테고리에 채널 추가)
- Nexon Open API Key는 봇 설정 파일이 아니라 **사용자에게 직접 입력받아** 사용 (캐릭터 등록 시 입력)
