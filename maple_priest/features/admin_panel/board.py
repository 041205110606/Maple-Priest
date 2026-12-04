"""관리자 채널 상태 메시지.

현재 버전, 마지막 확인 시간, 마지막 업데이트 시간, 다음 자동 확인 시간을 보여 주고
"업데이트" 버튼을 단다. 이 메시지는 **항상 채널 맨 아래(최신)** 에 있어야 하므로,
맨 아래가 아니면 새로 올리고 예전 상태 메시지는 지운다. 맨 아래면 내용이 바뀐 경우에만 임베드를 수정한다.
"""

import logging
from datetime import datetime

import discord

from ...core.maintenance import TRIGGER_LABELS, TRIGGER_MANUAL
from ...core.single_message import find_bot_messages, has_button, same_embed
from ...core.style import EMBED_COLOR
from ...version import RELEASES, VERSION
from .state import PanelState
from .ui.update_view import UPDATE_BUTTON_ID

log = logging.getLogger(__name__)

is_board_message = has_button(UPDATE_BUTTON_ID)


def _time(when: datetime | None) -> str:
    if when is None:
        return "기록 없음"
    ts = int(when.timestamp())
    return f"<t:{ts}:f> (<t:{ts}:R>)"  # 보는 사람의 시간대로 표시된다


def build_board_embed(state: PanelState, *, job_names: list[str], next_auto_run: datetime | None) -> discord.Embed:
    embed = discord.Embed(
        title="🛠️ 봇 상태",
        description=(
            "**업데이트** 버튼을 누르면 봇이 켜질 때와 1시간마다 하는 자동 업데이트를 지금 바로 실행합니다.\n"
            f"작업: {', '.join(job_names) if job_names else '없음'}"
        ),
        color=EMBED_COLOR,
    )
    embed.add_field(name="🏷️ 현재 버전", value=f"v{VERSION} ({RELEASES[-1].date})", inline=False)

    check = _time(state.last_checked_at)
    if state.last_checked_at is not None:
        how = TRIGGER_LABELS.get(state.last_check_trigger or "", "자동 확인")
        if state.last_check_trigger == TRIGGER_MANUAL and state.last_check_actor_id:
            how += f" · <@{state.last_check_actor_id}>"
        result = f"⚠️ 오류 {len(state.last_check_errors)}건" if state.last_check_errors else "✅ 정상"
        check += f"\n{how} · {result}"
    embed.add_field(name="🔍 마지막 확인 시간", value=check, inline=False)

    update = _time(state.last_updated_at)
    if state.last_updated_at is not None and state.last_update_kinds:
        update += "\n" + ", ".join(f"[{k}]" for k in state.last_update_kinds)
    embed.add_field(name="🆙 마지막 업데이트 시간", value=update, inline=False)

    embed.add_field(name="⏰ 다음 자동 확인", value=_time(next_auto_run), inline=False)
    embed.set_footer(text="업데이트 버튼은 관리자만 사용할 수 있습니다.")
    return embed


async def keep_board_latest(
    channel: discord.TextChannel,
    bot_user: discord.abc.User,
    embed: discord.Embed,
    view: discord.ui.View,
    *,
    known_id: int | None = None,
) -> discord.Message:
    """상태 메시지를 채널 맨 아래에 하나만 둔다. 남은 상태 메시지를 돌려준다."""
    latest = None
    async for message in channel.history(limit=1):
        latest = message

    if latest is not None and latest.author.id == bot_user.id and is_board_message(latest):
        board = latest
        if not same_embed(board, embed):
            await board.edit(embed=embed, view=view)
    else:
        board = await channel.send(embed=embed, view=view)
        log.info("#%s 맨 아래에 상태 메시지 게시", channel.name)

    # 위쪽에 남은 예전 상태 메시지 정리
    old = [m for m in await find_bot_messages(channel, bot_user, is_board_message) if m.id != board.id]
    for message in old:
        try:
            await message.delete()
        except discord.NotFound:
            pass
    if known_id and known_id != board.id and known_id not in {m.id for m in old}:
        try:
            await channel.get_partial_message(known_id).delete()
        except discord.NotFound:
            pass
    return board
