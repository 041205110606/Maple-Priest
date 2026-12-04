"""메이플스토리 스케줄러 정보 조회 응답 모델.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
원본 스펙: docs/nexon-openapi/maplestory/specs/scheduler.yaml
문서: docs/nexon-openapi/maplestory/scheduler.md

엔드포인트 응답 모델: CharacterStateResponse
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel

__all__ = ['CharacterStateResponse', 'CharacterStateResponseDailyContents', 'CharacterStateResponseBossContents']


@dataclass(kw_only=True)
class CharacterStateResponse(ApiModel):
    """캐릭터의 스케줄러 정보 조회 응답 (/maplestory/v1/scheduler/character-state)"""
    date: str | None = None  # 조회 기준일 (YYYY-MM-DD)
    character_name: str | None = None  # 캐릭터 명
    world_name: str | None = None  # 월드 명
    character_level: int | None = None  # 캐릭터 레벨
    character_class: str | None = None  # 캐릭터 직업
    daily_contents: list[CharacterStateResponseDailyContents] = field(default_factory=list)  # 일일 콘텐츠 정보
    weekly_contents: list[CharacterStateResponseDailyContents] = field(default_factory=list)  # 주간 콘텐츠 정보
    boss_contents: list[CharacterStateResponseBossContents] = field(default_factory=list)  # 보스 콘텐츠 정보
    weekly_boss_clear_count: int | None = None  # 주간 보스 처치 완료 횟수
    weekly_boss_clear_limit_count: int | None = None  # 주간 보스 처치 제한 횟수


@dataclass(kw_only=True)
class CharacterStateResponseDailyContents(ApiModel):
    """CharacterStateResponseDailyContents"""
    content_name: str | None = None  # 콘텐츠/퀘스트 명
    type: str | None = None  # 타입 ('contents', 'quest')
    registration_flag: str | None = None  # 인게임 스케줄러 등록 여부 (true/false)
    now_count: int | None = None  # 현재 완료 횟수/점수
    max_count: int | None = None  # 최대 완료 가능 횟수/점수
    quest_state: str | None = None  # 퀘스트인 경우 진행 상태 ("0":기타, "1":진행 중, "2":완료)


@dataclass(kw_only=True)
class CharacterStateResponseBossContents(ApiModel):
    """CharacterStateResponseBossContents"""
    content_name: str | None = None  # 보스 명
    difficulty: str | None = None  # 보스 난이도
    cycle: str | None = None  # 보스 초기화 주기
    list_order_no: int | None = None  # 리스트 순서
    registration_flag: str | None = None  # 인게임 스케줄러 등록 여부 (true/false)
    complete_flag: str | None = None  # 완료 여부 (true/false)
