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

### 명령어

| 명령어 | 설명 | 권한 |
| --- | --- | --- |
| `/프로필 사진변경 이미지:<파일>` | 봇의 프로필 사진을 변경합니다 (PNG, JPG, GIF, WEBP / 최대 8MB). 다음 시간대가 시작될 때까지 유지됩니다 | 관리자 |
| `/프로필 사진초기화` | 지금 시간대의 일정 사진으로 되돌립니다 | 관리자 |

**모든 명령어는 서버 관리자(관리자 권한 보유자)만 사용할 수 있습니다.** 관리자가 아니면 명령어 목록에도 보이지 않고, 실행하려 해도 거절됩니다. DM에서는 사용할 수 없습니다. Discord는 프로필 사진 변경 횟수를 짧은 시간 안에 제한하므로, 연속으로 바꾸면 잠시 기다려야 할 수 있습니다.

## 폴더 구조

```
maple_priest/                # 봇 소스 코드
├── __main__.py              # 실행 진입점 (python -m maple_priest)
├── core/                    # 봇 공통 기반
│   ├── bot.py               #   봇 본체, 불러올 기능 목록
│   ├── config.py            #   환경 변수 읽기
│   ├── checks.py            #   명령어 권한 검사 (관리자 여부)
│   └── tree.py              #   모든 명령어에 관리자 검사 적용
└── features/                # 기능 (기능 하나당 폴더 하나)
    └── profile/             #   프로필 사진 기능
        ├── commands.py      #     슬래시 명령어
        ├── scheduler.py     #     시간대별 자동 변경 작업
        ├── schedule.py      #     시간대별 사진 일정
        └── state.py         #     마지막 적용 사진 기록
assets/                      # 정적 리소스
└── avatars/                 #   프로필 사진 이미지
data/                        # 실행 중 생기는 데이터 (Git에 올리지 않음)
```

새 기능은 `maple_priest/features/<기능명>/`에 만들고 `core/bot.py`의 `EXTENSIONS`에 추가합니다.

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

## 예정 사항

- Nexon Open API(`https://open.api.nexon.com`)로 캐릭터 정보 조회 및 기록
- Nexon Open API Key는 봇 설정 파일이 아니라 **사용자에게 직접 입력받아** 사용
