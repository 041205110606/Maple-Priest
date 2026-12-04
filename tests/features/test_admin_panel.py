"""관리자 채널: 기록 임베드, 상태 메시지, 상태 저장."""

import asyncio
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock

import discord

from maple_priest.core.maintenance import (
    KIND_CHANNELS,
    KIND_FEATURE,
    TRIGGER_HOURLY,
    TRIGGER_MANUAL,
    Job,
    JobResult,
    MaintenanceReport,
)
from maple_priest.features.admin_panel.board import build_board_embed, keep_board_latest
from maple_priest.features.admin_panel.history import (
    bullets,
    build_change_embeds,
    build_manual_embed,
    build_release_embed,
)
from maple_priest.features.admin_panel.state import PanelState
from maple_priest.features.admin_panel.ui.update_view import UPDATE_BUTTON_ID, UpdateView
from maple_priest.version import RELEASES, VERSION

NOW = datetime(2026, 12, 4, 3, 0, tzinfo=timezone.utc)
BOT_ID = 1


def _result(name, kind, changes=(), **kw):
    async def run(bot):
        return JobResult()
    return JobResult(changes=list(changes), job=Job(name, kind, run), **kw)


def _report(trigger, *results, actor_id=None):
    return MaintenanceReport(trigger, NOW, NOW, list(results), actor_id=actor_id)


# --- 기록 임베드 ---

def test_bullets_truncates_long_lists():
    text = bullets([f"카테고리 {i} → 새 이름 {i}" for i in range(500)], limit=300)
    assert len(text) <= 300 and text.endswith("건") and "… 외 " in text
    assert bullets(["a", "b"]) == "• a\n• b"


def test_release_embed():
    embed = build_release_embed(RELEASES[-1], NOW)
    assert embed.title == f"[신규 업데이트] v{VERSION}"
    assert all(change in embed.description for change in RELEASES[-1].changes)


def test_change_embeds_one_per_kind_and_none_when_unchanged():
    report = _report(
        TRIGGER_HOURLY,
        _result("로비 안내", KIND_FEATURE, ["캐릭터 등록 안내 임베드를 최신 내용으로 수정"]),
        _result("채널/카테고리 이름", KIND_CHANNELS, ["철수-사제 → 영희-사제"]),
        _result("사용 방법 안내", KIND_FEATURE),
    )
    embeds = build_change_embeds(report)
    assert [kind for kind, _ in embeds] == [KIND_FEATURE, KIND_CHANNELS]
    assert [e.title for _, e in embeds] == ["[기능 소급 적용]", "[채널/카테고리 소급 적용]"]
    assert "철수-사제 → 영희-사제" in embeds[1][1].description
    assert build_change_embeds(_report(TRIGGER_HOURLY, _result("로비 안내", KIND_FEATURE))) == []


def test_manual_embed_lists_actor_and_every_job():
    report = _report(
        TRIGGER_MANUAL,
        _result("로비 안내", KIND_FEATURE, summary="최신 상태"),
        _result("채널/카테고리 이름", KIND_CHANNELS, ["a → b"], summary="확인 1개", notes=["x: 서버에 없음"]),
        _result("사용 방법 안내", KIND_FEATURE, error="ChannelNotFound: 없음"),
        actor_id=42,
    )
    embed = build_manual_embed(report)
    assert embed.title == "[수동 업데이트]"
    assert "<@42>" in embed.description and "변경 1건" in embed.description and "오류 1건" in embed.description
    assert [f.name for f in embed.fields] == ["로비 안내", "채널/카테고리 이름", "사용 방법 안내"]
    assert "a → b" in embed.fields[1].value and "서버에 없음" in embed.fields[1].value
    assert "오류" in embed.fields[2].value
    assert "변경 없음" in build_manual_embed(_report(TRIGGER_MANUAL, actor_id=1)).description


# --- 상태 메시지 ---

def test_board_embed_fields():
    state = PanelState(
        last_checked_at=NOW, last_check_trigger=TRIGGER_MANUAL, last_check_actor_id=42,
        last_updated_at=NOW, last_update_kinds=["수동 업데이트"],
    )
    embed = build_board_embed(state, job_names=["로비 안내"], next_auto_run=NOW)
    names = [f.name for f in embed.fields]
    assert names == ["🏷️ 현재 버전", "🔍 마지막 확인 시간", "🆙 마지막 업데이트 시간", "⏰ 다음 자동 확인"]
    ts = int(NOW.timestamp())
    assert VERSION in embed.fields[0].value
    assert f"<t:{ts}:f>" in embed.fields[1].value and "<@42>" in embed.fields[1].value
    assert "[수동 업데이트]" in embed.fields[2].value
    empty = build_board_embed(PanelState(), job_names=[], next_auto_run=None)
    assert empty.fields[1].value == "기록 없음"


def _board_message(embed=None):
    message = MagicMock(spec=discord.Message)
    message.id = id(message)
    message.author.id = BOT_ID
    message.embeds = [embed] if embed else []
    button = MagicMock(custom_id=UPDATE_BUTTON_ID)
    message.components = [MagicMock(children=[button])]
    message.edit = AsyncMock()
    message.delete = AsyncMock()
    return message


def _other_message():
    message = MagicMock(spec=discord.Message)
    message.id = id(message)
    message.author.id = 99
    message.components = []
    return message


def _channel(newest_first):
    channel = MagicMock(spec=discord.TextChannel)
    channel.name = "관리자-전용"

    async def history(limit):
        for m in newest_first[:limit]:
            yield m

    channel.history = history
    channel.send = AsyncMock(side_effect=lambda **kw: _board_message(kw["embed"]))
    return channel


def _bot_user():
    user = MagicMock()
    user.id = BOT_ID
    return user


def _run_keep(channel, embed, **kw):
    async def main():
        return await keep_board_latest(channel, _bot_user(), embed, UpdateView(), **kw)
    return asyncio.run(main())


def test_board_stays_when_already_latest():
    embed = discord.Embed(title="상태")
    board = _board_message(embed)
    channel = _channel([board, _other_message()])
    assert _run_keep(channel, embed) is board
    channel.send.assert_not_awaited()
    board.edit.assert_not_awaited()


def test_board_edits_only_embed_when_latest_but_changed():
    board = _board_message(discord.Embed(title="예전"))
    channel = _channel([board])
    assert _run_keep(channel, discord.Embed(title="새 상태")) is board
    board.edit.assert_awaited_once()
    channel.send.assert_not_awaited()


def test_board_moves_to_bottom_when_something_was_posted_after_it():
    old_board = _board_message(discord.Embed(title="상태"))
    channel = _channel([_other_message(), old_board])  # 상태 메시지 뒤에 다른 메시지가 올라옴
    new_board = _run_keep(channel, discord.Embed(title="상태"))
    channel.send.assert_awaited_once()
    assert new_board is not old_board
    old_board.delete.assert_awaited_once()


# --- 상태 저장 ---

def test_state_round_trip(tmp_path):
    path = tmp_path / "admin_panel.json"
    state = PanelState(announced_version="0.5.0", board_message_id=123, last_checked_at=NOW,
                       last_check_errors=["로비 안내: 오류"], last_update_kinds=["신규 업데이트"])
    state.save(path)
    assert PanelState.load(path) == state
    assert PanelState.load(tmp_path / "없음.json") == PanelState()
    path.write_text("{깨진 파일", encoding="utf-8")
    assert PanelState.load(path) == PanelState()


# --- 결과 처리 흐름 ---

def _panel(tmp_path, monkeypatch):
    from maple_priest.features.admin_panel import listeners, state as state_module

    monkeypatch.setattr(state_module, "STATE_FILE", tmp_path / "admin_panel.json")
    channel = MagicMock(spec=discord.TextChannel)
    channel.send = AsyncMock()
    bot = MagicMock()
    bot.config.admin_channel_id = 555
    bot.get_channel.return_value = channel
    panel = listeners.AdminPanel(bot)
    panel.refresh_board = AsyncMock()
    return panel, channel


def _titles(channel):
    return [c.kwargs["embed"].title for c in channel.send.await_args_list]


def test_first_start_announces_version_then_only_changes(tmp_path, monkeypatch):
    panel, channel = _panel(tmp_path, monkeypatch)

    # 봇 시작: 새 버전 알림 + 바뀐 것 기록
    startup = _report("startup", _result("로비 안내", KIND_FEATURE, ["수정"]))
    asyncio.run(panel.on_maintenance_report(startup))
    assert _titles(channel) == [f"[신규 업데이트] v{VERSION}", "[기능 소급 적용]"]
    assert panel.state.announced_version == VERSION
    assert panel.state.last_update_kinds == ["신규 업데이트", "기능 소급 적용"]
    panel.refresh_board.assert_awaited()

    # 1시간 뒤: 바뀐 것이 없으면 기록 없음 (상태 메시지만 갱신)
    channel.send.reset_mock()
    asyncio.run(panel.on_maintenance_report(_report(TRIGGER_HOURLY, _result("로비 안내", KIND_FEATURE))))
    assert _titles(channel) == []
    assert PanelState.load().announced_version == VERSION  # 파일에도 저장됨


def test_manual_update_always_recorded(tmp_path, monkeypatch):
    panel, channel = _panel(tmp_path, monkeypatch)
    panel.state.announced_version = VERSION
    asyncio.run(panel.on_maintenance_report(_report(TRIGGER_MANUAL, _result("로비 안내", KIND_FEATURE), actor_id=7)))
    assert _titles(channel) == ["[수동 업데이트]"]
    assert panel.state.last_check_actor_id == 7


def test_same_auto_error_is_recorded_once(tmp_path, monkeypatch):
    panel, channel = _panel(tmp_path, monkeypatch)
    panel.state.announced_version = VERSION
    failing = _report(TRIGGER_HOURLY, _result("로비 안내", KIND_FEATURE, error="권한 없음"))
    asyncio.run(panel.on_maintenance_report(failing))
    asyncio.run(panel.on_maintenance_report(failing))
    assert _titles(channel) == ["[자동 업데이트 오류]"]
