"""상태 메시지의 "업데이트" 버튼: 자동 업데이트 작업을 지금 바로 실행한다 (관리자만)."""

import discord

from ....core.checks import is_admin
from ....core.maintenance import TRIGGER_MANUAL

UPDATE_BUTTON_ID = "maple_priest:admin_update"


class UpdateView(discord.ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)  # 봇 재시작 후에도 동작하도록 고정 custom_id 사용

    @discord.ui.button(label="업데이트", emoji="🔄", style=discord.ButtonStyle.primary, custom_id=UPDATE_BUTTON_ID)
    async def update(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        # 버튼은 슬래시 명령어 권한 검사(core/tree.py)를 거치지 않으므로 여기서 직접 확인한다.
        if not is_admin(interaction):
            await interaction.response.send_message("관리자만 사용할 수 있는 버튼입니다.", ephemeral=True)
            return
        maintenance = interaction.client.maintenance
        if maintenance.busy:
            await interaction.response.send_message(
                "이미 업데이트가 진행 중입니다. 잠시 뒤 다시 눌러 주세요.", ephemeral=True
            )
            return

        await interaction.response.defer(ephemeral=True, thinking=True)
        report = await maintenance.run(TRIGGER_MANUAL, actor=interaction.user)
        text = f"업데이트를 마쳤습니다. 변경 {report.change_count}건"
        if report.errors:
            text += f", 오류 {len(report.errors)}건"
        await interaction.followup.send(text + ". 자세한 내용은 [수동 업데이트] 기록을 확인하세요.", ephemeral=True)
