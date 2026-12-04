"""관리자 채널에 남기는 기록 임베드.

제목은 "[분류]" (예: [신규 업데이트], [기능 소급 적용], [채널/카테고리 소급 적용], [수동 업데이트]),
내용은 무엇이 바뀌었는지 목록으로 쓴다.
"""

import discord

from ...core.maintenance import (
    KIND_ERROR,
    KIND_MANUAL,
    KIND_RELEASE,
    TRIGGER_LABELS,
    MaintenanceReport,
)
from ...core.style import EMBED_COLOR
from ...version import Release

DESCRIPTION_LIMIT = 4000
FIELD_LIMIT = 1024
MAX_FIELDS = 25


def bullets(lines: list[str], limit: int = DESCRIPTION_LIMIT) -> str:
    """• 목록. 길이 제한을 넘으면 뒤를 "… 외 N건" 으로 줄인다."""
    out: list[str] = []
    used = 0
    for i, line in enumerate(lines):
        text = f"• {line}"
        if len(text) > limit // 2:
            text = text[: limit // 2 - 1] + "…"
        left_after = len(lines) - i - 1
        reserve = len(f"… 외 {left_after}건") + 1 if left_after else 0
        if used + len(text) + reserve > limit:
            out.append(f"… 외 {len(lines) - i}건")
            break
        out.append(text)
        used += len(text) + 1
    return "\n".join(out)


def _embed(kind: str, description: str, footer: str, when) -> discord.Embed:
    embed = discord.Embed(title=f"[{kind}]", description=description, color=EMBED_COLOR, timestamp=when)
    embed.set_footer(text=footer)
    return embed


def build_release_embed(release: Release, when) -> discord.Embed:
    embed = _embed(KIND_RELEASE, bullets(list(release.changes)), f"버전 {release.version} · {release.date}", when)
    embed.title = f"[{KIND_RELEASE}] v{release.version}"
    return embed


def build_change_embeds(report: MaintenanceReport) -> list[tuple[str, discord.Embed]]:
    """자동 확인에서 바뀐 것이 있는 분류마다 (분류, 기록) 하나. 바뀐 것이 없으면 빈 목록."""
    footer = TRIGGER_LABELS.get(report.trigger, report.trigger)
    return [
        (kind, _embed(kind, bullets(lines), footer, report.finished_at))
        for kind, lines in report.changes_by_kind().items()
    ]


def build_error_embed(report: MaintenanceReport) -> discord.Embed:
    lines = [f"{r.job.name if r.job else '?'}: {r.error}" for r in report.errors]
    footer = TRIGGER_LABELS.get(report.trigger, report.trigger)
    return _embed(KIND_ERROR, bullets(lines), footer, report.finished_at)


def _job_field_value(result) -> str:
    parts = []
    if result.error:
        parts.append(f"⚠️ 오류: {result.error}")
    elif result.summary:
        parts.append(result.summary)
    if result.changes:
        parts.append(bullets(result.changes, FIELD_LIMIT // 2))
    if result.notes:
        parts.append("건너뜀:\n" + bullets(result.notes, FIELD_LIMIT // 3))
    value = "\n".join(parts) or "변경 없음"
    return value if len(value) <= FIELD_LIMIT else value[: FIELD_LIMIT - 1] + "…"


def build_manual_embed(report: MaintenanceReport) -> discord.Embed:
    actor = f"<@{report.actor_id}>" if report.actor_id else "알 수 없음"
    if report.change_count:
        result = f"변경 {report.change_count}건"
    else:
        result = "변경 없음 (모두 최신 상태)"
    if report.errors:
        result += f", 오류 {len(report.errors)}건"
    embed = _embed(KIND_MANUAL, f"실행: {actor}\n결과: {result}", TRIGGER_LABELS[report.trigger], report.finished_at)
    for r in report.results[:MAX_FIELDS]:
        embed.add_field(name=r.job.name if r.job else "작업", value=_job_field_value(r), inline=False)
    return embed
