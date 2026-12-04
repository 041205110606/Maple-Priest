"""사용 방법 안내 임베드가 디스코드 제한 안에 들어가는지."""

from maple_priest.features.usage_guide.content import build_usage_embed


def test_embed_fits_discord_limits():
    embed = build_usage_embed(1578286530013691945)
    assert len(embed.title) <= 256
    assert len(embed.description) <= 4096
    assert len(embed.fields) <= 25
    for f in embed.fields:
        assert len(f.name) <= 256 and len(f.value) <= 1024, f.name
    assert len(embed) <= 6000


def test_no_admin_only_content():
    # 모든 사용자가 보는 안내라 관리자 전용 명령어는 넣지 않는다
    embed = build_usage_embed(1578286530013691945)
    text = embed.description + "".join(f.name + f.value for f in embed.fields)
    assert "관리자 명령어" not in text and "/프로필" not in text
    assert "프로필 사진" not in text  # 봇 프로필 사진 안내도 넣지 않는다


def test_lobby_channel_is_linked():
    embed = build_usage_embed(1578286530013691945)
    assert any("<#1578286530013691945>" in f.value for f in embed.fields)
    assert any("로비" in f.value for f in build_usage_embed(None).fields)
