"""버전과 변경 내용."""

from maple_priest.version import RELEASES, VERSION, parse_version, releases_since


def test_releases_are_in_order_and_unique():
    versions = [parse_version(r.version) for r in RELEASES]
    assert versions == sorted(versions) and len(set(versions)) == len(versions)
    assert VERSION == RELEASES[-1].version
    assert all(r.changes for r in RELEASES)


def test_releases_since():
    assert releases_since(None) == [RELEASES[-1]]  # 처음엔 현재 버전만 알린다
    assert releases_since(VERSION) == []
    assert releases_since("0.0.1") == list(RELEASES)
    assert releases_since("엉뚱한 값") == [RELEASES[-1]]
    assert releases_since("99.0.0") == []
