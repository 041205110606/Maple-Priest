# Maple-Priest

[Nexon Open API](https://open.api.nexon.com)를 활용해 메이플스토리 캐릭터 정보를 기록하는 디스코드 봇입니다.

## 기능

| 명령어 | 설명 | 권한 |
| --- | --- | --- |
| `/프로필 사진변경 이미지:<파일>` | 봇의 프로필 사진을 변경합니다 (PNG, JPG, GIF, WEBP / 최대 8MB) | 봇 소유자 |
| `/프로필 사진초기화` | 봇의 프로필 사진을 기본 이미지로 되돌립니다 | 봇 소유자 |

봇 프로필 사진은 모든 서버에 공통으로 적용되므로 봇 소유자만 바꿀 수 있습니다. Discord는 프로필 사진 변경 횟수를 짧은 시간 안에 제한하므로, 연속으로 바꾸면 잠시 기다려야 할 수 있습니다.

## 실행 방법

Python 3.10 이상이 필요합니다.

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
| `DEV_GUILD_ID` | X | 개발용 서버 ID. 설정하면 슬래시 명령어가 그 서버에 바로 반영됩니다 |

## 예정 사항

- Nexon Open API(`https://open.api.nexon.com`)로 캐릭터 정보 조회 및 기록
- Nexon Open API Key는 봇 설정 파일이 아니라 **사용자에게 직접 입력받아** 사용
