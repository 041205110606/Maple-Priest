"""엔드포인트 요청 만들기(인자 검사)와 클라이언트 오류 처리."""

from datetime import date

import pytest

from maple_priest.nexon import NexonAPIError, endpoints
from maple_priest.nexon.errors import ERROR_CODES


def test_build_request_query_and_header():
    query, headers = endpoints.CHARACTER_BASIC.build_request("KEY", {"ocid": "abc", "date": date(2026, 1, 2)})
    assert query == {"ocid": "abc", "date": "2026-01-02"}
    assert headers == {"x-nxopen-api-key": "KEY"}


def test_optional_none_is_dropped():
    query, _ = endpoints.CHARACTER_BASIC.build_request("KEY", {"ocid": "abc", "date": None})
    assert query == {"ocid": "abc"}


def test_missing_required_param():
    with pytest.raises(TypeError, match="ocid"):
        endpoints.CHARACTER_BASIC.build_request("KEY", {})


def test_unknown_param():
    with pytest.raises(TypeError, match="ocdi"):
        endpoints.CHARACTER_BASIC.build_request("KEY", {"ocdi": "abc"})


def test_api_key_required():
    with pytest.raises(TypeError, match="API Key"):
        endpoints.CHARACTER_BASIC.build_request(None, {"ocid": "abc"})


def test_python_keyword_param_name():
    # 쿼리 이름 "class" 는 파이썬 인자 이름으로 class_ 를 쓴다
    ranking = endpoints.RANKING_OVERALL
    assert any(p.name == "class" and p.arg == "class_" for p in ranking.params)
    query, _ = ranking.build_request("KEY", {"date": "2026-01-01", "class_": "전사-히어로"})
    assert query["class"] == "전사-히어로"


def test_legacy_endpoint_uses_its_own_header():
    legacy = endpoints.LEGACY_OUID
    assert not legacy.uses_api_key
    query, headers = legacy.build_request(None, {"x_nxopen_legacy_api_key": "LEGACY"})
    assert headers == {"x-nxopen-legacy-api-key": "LEGACY"} and query == {}


def test_error_messages_for_every_official_code():
    for code in ERROR_CODES:
        assert NexonAPIError(400, code, "").user_message == ERROR_CODES[code].user_message
    assert "연결" in NexonAPIError(0, "CONNECTION", "").user_message
