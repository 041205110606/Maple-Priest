"""환경 변수 읽기: 줄이 없으면 기본값, 비워 두면 끔."""

from maple_priest.core import config


def _load(monkeypatch, **env):
    monkeypatch.setattr(config, "load_dotenv", lambda: None)  # 실제 .env 파일은 읽지 않는다
    for name in ["DISCORD_TOKEN", *config.DEFAULTS]:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("DISCORD_TOKEN", "token")
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return config.load_config()


def test_defaults_when_missing(monkeypatch):
    c = _load(monkeypatch)
    assert c.admin_channel_id == 1578329880712708156
    assert c.lobby_channel_id == 1578286530013691945
    assert c.usage_channel_id == 1578305194884861962
    assert c.guild_id == 1578286451563565066


def test_empty_value_turns_off_and_value_overrides(monkeypatch):
    c = _load(monkeypatch, ADMIN_CHANNEL_ID="", LOBBY_CHANNEL_ID=" 123 ")
    assert c.admin_channel_id is None
    assert c.lobby_channel_id == 123
