# Maple-Priest 작업 규칙

메이플스토리 캐릭터 정보를 기록하는 디스코드 봇 (Python, discord.py). 전체 설명은 README.md.

## 사용자와의 약속
- 사용자에게 하는 설명은 모두 한국어로, 무엇을 왜 하는지 이해할 수 있게 쓴다.
- 코드는 **역할별로 폴더를 나눈다** (core/, nexon/, storage/, features/<기능>/, features/<기능>/ui/ ...). 파일이 커지면 역할 단위로 쪼갠다.
- 봇 안내 문구는 한국어.
- **작업을 마치면 항상 로컬 테스트 가이드를 준다**: Windows CMD 기준으로 받아오기(`git pull`) → 패키지 설치(바뀐 경우) → `.env` 변경(필요한 경우) → 테스트 실행 → 봇 실행 → 디스코드에서 확인할 항목 체크리스트.
  - 저장소 위치: `C:\Users\cms4\OneDrive\OneDrive - 아이티언\1. 개인 폴더\MP\maple-priest`
  - 가상환경 활성화 없이 `.venv\Scripts\python` 으로 실행하는 형태로 안내한다.

## 봇 동작 원칙 (사용자가 정한 것)
- 봇 전용 서버: 메이플 키우기 `1578286451563565066`. 슬래시 명령어는 이 서버에만 등록 (`GUILD_ID`).
- **모든 슬래시 명령어는 서버 관리자만** 사용 (`core/tree.py`). 버튼/입력 창 같은 컴포넌트는 누구나 (단, 관리자 채널의 업데이트 버튼은 관리자만, 버튼 안에서 `is_admin` 으로 직접 검사).
- 로비 채널 `1578286530013691945` 의 캐릭터 등록 안내 메시지는 **하나만 계속 유지**한다. 별말 없으면 다시 올리지 말고 **임베드만 수정**한다.
- 사용방법 채널 `1578305194884861962` 의 사용 방법 안내도 로비와 같이 **메시지 하나만 유지, 임베드만 수정**. 기능을 추가/변경하면 **반드시 `features/usage_guide/content.py` 도 고치고 `GUIDE_UPDATED` 날짜를 바꾼다.** (`core/single_message.py` 사용) **관리자 전용 명령어/기능과 봇 프로필 사진 관련 내용은 사용 방법 안내에 넣지 않는다** (모든 사용자가 봄).
- 관리자 채널 `1578329880712708156` (`ADMIN_CHANNEL_ID`, `features/admin_panel/`): 봇이 한 일을 `[분류]` 제목의 기록으로 남긴다 (메시지 하나 유지 규칙 없음). 상태 메시지(현재 버전, 마지막 확인/업데이트 시간, 업데이트 버튼)는 **항상 채널 맨 아래**에 둔다.
- 봇 시작 시 + 1시간마다 + 업데이트 버튼으로 실행되는 작업은 `core/maintenance.py` 에 등록한다 (`bot.maintenance.register`). 새 자동 작업도 여기에 등록해야 기록과 업데이트 버튼에 포함된다.
- **기능을 추가/변경하면 `maple_priest/version.py` 의 `RELEASES` 에 새 버전을 추가한다** → 관리자 채널에 `[신규 업데이트]` 로 자동 기록된다.
- 모든 임베드 색은 `core/style.py` 의 `EMBED_COLOR` (주황버섯 갓 색 `#F28A1E`).
- Nexon Open API Key는 봇 설정이 아니라 **사용자에게 입력받아** 쓴다 (캐릭터 등록 시 입력, `storage` 에 저장).
- 캐릭터 하나는 서버에서 한 사람만 등록할 수 있다.
- 캐릭터 카테고리 이름은 `서버이름(display_name)-캐릭터명`, 첫 채널은 `캐릭터-정보`. 규칙은 `features/character_register/naming.py` 한 곳에서 정하고, 봇 시작 시 + 1시간마다 기존 것에도 소급 적용한다(`sync.py`). 이름 규칙을 바꾸면 소급 적용도 자동으로 따라간다.

## Nexon Open API
- 문서: `docs/nexon-openapi/maplestory/README.md` (분류별 `<분류>.md` 에 파라미터·요청 예시·응답 필드 트리). 원본 YAML: `docs/nexon-openapi/maplestory/specs/`.
- 호출: `await bot.nexon.get(endpoints.<상수>, api_key, **인자)` → `schemas.<분류>.<모델>`. 인자 이름은 문서의 "인자 (파이썬)" 열 (예: `class` → `class_`).
- 장비 옵션의 STR/INT 키 `str`, `int` 는 모델 속성 `str_`, `int_` (원래 키는 metadata 로 매핑).
- 오류: `NexonAPIError.user_message` 를 사용자에게 보여준다. 코드표는 `nexon/errors.py`.
- `nexon/endpoints.py`, `nexon/schemas/*.py`(`_base.py` 제외), `docs/nexon-openapi/` 는 **생성 파일**: 직접 고치지 말고 `tools/nexon_spec` 을 고친 뒤 `python -m tools.nexon_spec --offline` 으로 다시 생성.

## 개발
- 테스트: `pip install -r requirements-dev.txt` 후 `python -m pytest`.
- 사용자는 PC(Windows, OneDrive 폴더)에서 `git pull` 후 봇을 실행해 로컬 테스트한다. `.env` 에 새 설정이 필요하면 꼭 알린다.
- 클라우드 세션에서는 Discord WebSocket(gateway)이 막혀 있어 봇을 상시 실행할 수 없다 (REST 호출만 가능).
