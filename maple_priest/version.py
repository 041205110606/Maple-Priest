"""봇 버전과 버전별 변경 내용.

기능을 추가하거나 바꾸면 RELEASES 끝에 새 버전을 추가한다 (오래된 것 → 최신 순).
봇이 새 버전으로 처음 켜지면 관리자 채널에 "[신규 업데이트]" 기록으로 변경 내용이 올라간다.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Release:
    version: str
    date: str
    changes: tuple[str, ...]


RELEASES: tuple[Release, ...] = (
    Release("0.1.0", "2026-12-04", (
        "평일/주말 시간대별 봇 프로필 사진 자동 변경",
        "관리자 전용 /프로필 사진변경, /프로필 사진초기화 명령어",
    )),
    Release("0.2.0", "2026-12-04", (
        "로비 채널 캐릭터 등록 안내 메시지와 등록 버튼",
        "캐릭터 확인(맞아요/아니에요) 후 본인 전용 카테고리/채널 생성",
        "메이플스토리 Nexon Open API 전체 스펙 정리",
    )),
    Release("0.3.0", "2026-12-04", (
        "캐릭터 이미지 3배 확대",
        "카테고리 이름을 서버 별명-캐릭터명으로, 첫 채널을 캐릭터-정보로 변경",
        "봇 시작 시와 1시간마다 기존 카테고리/채널 이름 소급 적용",
    )),
    Release("0.4.0", "2026-12-04", (
        "사용방법 채널에 사용 방법 안내 메시지 유지",
        "사용 방법 안내에서 관리자 전용 내용과 봇 프로필 사진 안내 제외",
    )),
    Release("0.5.0", "2026-12-04", (
        "관리자 채널에 봇 작업 기록(신규 업데이트, 기능 소급 적용, 채널/카테고리 소급 적용, 수동 업데이트) 남기기",
        "관리자 채널 맨 아래에 현재 버전, 마지막 확인/업데이트 시간을 보여 주는 상태 메시지와 업데이트 버튼",
        "로비/사용 방법 안내 확인도 1시간마다 자동으로 실행",
    )),
)

VERSION = RELEASES[-1].version


def parse_version(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def releases_since(version: str | None) -> list[Release]:
    """version 이후에 나온 버전들 (오래된 것 → 최신). 기록이 없으면 현재 버전만."""
    if version is None:
        return [RELEASES[-1]]
    try:
        current = parse_version(version)
    except ValueError:
        return [RELEASES[-1]]
    return [r for r in RELEASES if parse_version(r.version) > current]
