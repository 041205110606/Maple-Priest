"""자동 업데이트 작업 실행기."""

import asyncio

from maple_priest.core.maintenance import (
    KIND_CHANNELS,
    KIND_FEATURE,
    TRIGGER_MANUAL,
    JobResult,
    Maintenance,
)


class _User:
    id = 42


def test_runs_jobs_in_order_and_groups_changes():
    order = []

    def job(name, changes):
        async def run(bot):
            order.append(name)
            return JobResult(changes=changes)
        return run

    m = Maintenance(bot=None)
    m.register("로비", KIND_FEATURE, job("로비", ["로비 수정"]))
    m.register("이름", KIND_CHANNELS, job("이름", ["a → b", "c → d"]))
    m.register("사용법", KIND_FEATURE, job("사용법", []))
    report = asyncio.run(m.run(TRIGGER_MANUAL, actor=_User()))

    assert order == ["로비", "이름", "사용법"]
    assert report.change_count == 3 and report.actor_id == 42
    assert report.changes_by_kind() == {KIND_FEATURE: ["로비 수정"], KIND_CHANNELS: ["a → b", "c → d"]}


def test_failing_job_does_not_stop_others_and_listeners_get_report():
    async def broken(bot):
        raise RuntimeError("채널 없음")

    async def ok(bot):
        return JobResult(changes=["수정"])

    received = []

    async def listener(report):
        received.append(report)

    async def broken_listener(report):
        raise ValueError("리스너 오류")

    m = Maintenance(bot=None)
    m.register("고장", KIND_FEATURE, broken)
    m.register("정상", KIND_FEATURE, ok)
    m.add_listener(broken_listener)
    m.add_listener(listener)
    report = asyncio.run(m.run("hourly"))

    assert [r.job.name for r in report.errors] == ["고장"]
    assert "채널 없음" in report.errors[0].error
    assert report.change_count == 1
    assert received == [report] and m.last_report is report


def test_runs_one_at_a_time():
    m = Maintenance(bot=None)
    seen_busy = []

    async def job(bot):
        seen_busy.append(m.busy)
        await asyncio.sleep(0.01)
        return JobResult()

    m.register("작업", KIND_FEATURE, job)

    async def main():
        await asyncio.gather(m.run("hourly"), m.run(TRIGGER_MANUAL))

    asyncio.run(main())
    assert seen_busy == [True, True] and not m.busy
