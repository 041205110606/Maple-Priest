"""자동 업데이트 작업 묶음.

봇이 켜질 때, 그 뒤 1시간마다(maintenance_loop.py), 그리고 관리자 채널의 "업데이트" 버튼을 누를 때
같은 작업을 같은 순서로 실행한다. 각 기능은 setup 에서 register() 로 작업을 등록하고,
관리자 채널 기능은 add_listener() 로 실행 결과(MaintenanceReport)를 받아 기록을 남긴다.

작업 함수는 `async def job(bot) -> JobResult` 형태이며, 바뀐 것이 있으면 changes 에 적는다.
작업이 예외를 내면 다른 작업은 계속 진행하고, 그 작업의 결과에 error 로 남긴다.
"""

import asyncio
import logging
from collections import defaultdict
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any

import discord

log = logging.getLogger(__name__)

INTERVAL = timedelta(hours=1)

# 실행 계기
TRIGGER_STARTUP = "startup"
TRIGGER_HOURLY = "hourly"
TRIGGER_MANUAL = "manual"
TRIGGER_LABELS = {
    TRIGGER_STARTUP: "봇 시작 시 자동 확인",
    TRIGGER_HOURLY: "1시간마다 자동 확인",
    TRIGGER_MANUAL: "수동 업데이트",
}

# 기록 분류 (관리자 채널 기록의 제목이 된다)
KIND_RELEASE = "신규 업데이트"
KIND_FEATURE = "기능 소급 적용"
KIND_CHANNELS = "채널/카테고리 소급 적용"
KIND_MANUAL = "수동 업데이트"
KIND_ERROR = "자동 업데이트 오류"


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class JobResult:
    changes: list[str] = field(default_factory=list)  # 실제로 바뀐 것
    summary: str = ""                                  # 한 줄 요약 (예: "확인 3개, 이름 변경 1건")
    notes: list[str] = field(default_factory=list)     # 바뀌진 않았지만 알아둘 것 (건너뜀 등)
    error: str | None = None
    job: "Job | None" = None                           # 실행기가 채운다


JobFunc = Callable[[Any], Awaitable[JobResult]]


@dataclass(frozen=True)
class Job:
    name: str   # 예: "로비 안내"
    kind: str   # 바뀐 것이 있을 때 남길 기록 분류
    run: JobFunc


@dataclass
class MaintenanceReport:
    trigger: str
    started_at: datetime
    finished_at: datetime
    results: list[JobResult]
    actor_id: int | None = None  # 수동 실행한 사람

    @property
    def change_count(self) -> int:
        return sum(len(r.changes) for r in self.results)

    @property
    def errors(self) -> list[JobResult]:
        return [r for r in self.results if r.error]

    def changes_by_kind(self) -> dict[str, list[str]]:
        grouped: dict[str, list[str]] = defaultdict(list)
        for r in self.results:
            if r.changes and r.job:
                grouped[r.job.kind].extend(r.changes)
        return dict(grouped)


ReportListener = Callable[[MaintenanceReport], Awaitable[None]]


class Maintenance:
    def __init__(self, bot: Any) -> None:
        self.bot = bot
        self.jobs: list[Job] = []
        self._listeners: list[ReportListener] = []
        self._lock = asyncio.Lock()
        self.next_auto_run: datetime | None = None  # 다음 자동 실행 예정 시각 (반복 작업이 채움)
        self.last_report: MaintenanceReport | None = None

    def register(self, name: str, kind: str, run: JobFunc) -> None:
        self.jobs.append(Job(name, kind, run))

    def add_listener(self, listener: ReportListener) -> None:
        self._listeners.append(listener)

    @property
    def busy(self) -> bool:
        return self._lock.locked()

    async def run(self, trigger: str, actor: discord.abc.User | None = None) -> MaintenanceReport:
        # 자동 실행과 수동 실행이 겹치지 않게 한 번에 하나만 실행한다.
        async with self._lock:
            started = utcnow()
            results = []
            for job in self.jobs:
                try:
                    result = await job.run(self.bot)
                except Exception as e:
                    log.exception("자동 업데이트 작업 실패: %s", job.name)
                    result = JobResult(error=f"{type(e).__name__}: {e}")
                result.job = job
                results.append(result)

            report = MaintenanceReport(
                trigger=trigger,
                started_at=started,
                finished_at=utcnow(),
                results=results,
                actor_id=actor.id if actor else None,
            )
            self.last_report = report
            log.info(
                "자동 업데이트 작업 완료 (%s): 변경 %d건, 오류 %d건",
                TRIGGER_LABELS.get(trigger, trigger), report.change_count, len(report.errors),
            )
            for listener in self._listeners:
                try:
                    await listener(report)
                except Exception:
                    log.exception("자동 업데이트 결과 처리 중 오류")
            return report
