"""엔드포인트 정의 형식과 요청 만들기.

실제 엔드포인트 목록은 endpoints.py (tools/nexon_spec 로 생성)에 있다.
"""

from dataclasses import dataclass
from datetime import date, datetime
from typing import Any, Generic, TypeVar

from .schemas._base import ApiModel

M = TypeVar("M", bound=ApiModel)

API_KEY_HEADER = "x-nxopen-api-key"


@dataclass(frozen=True)
class Param:
    name: str                     # 실제 요청 이름 (예: "class", "x-nxopen-legacy-api-key")
    arg: str                      # 파이썬 인자 이름 (예: "class_", "x_nxopen_legacy_api_key")
    location: str                 # "query" 또는 "header"
    required: bool
    description: str
    enum: tuple[str, ...] = ()    # 문서에 적힌 허용 값 (참고용, 검사하지 않음)


@dataclass(frozen=True)
class Endpoint(Generic[M]):
    name: str                     # 상수 이름 (예: "CHARACTER_BASIC")
    path: str                     # 예: "/maplestory/v1/character/basic"
    category: str                 # 예: "character"
    summary: str                  # 예: "기본 정보 조회"
    model: type[M]                # 200 응답 모델
    params: tuple[Param, ...]
    uses_api_key: bool = True     # x-nxopen-api-key 헤더 사용 여부

    def build_request(self, api_key: str | None, kwargs: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
        """(query, headers) 를 만든다. 인자가 틀리면 TypeError."""
        by_arg = {p.arg: p for p in self.params}
        unknown = set(kwargs) - set(by_arg)
        if unknown:
            raise TypeError(f"{self.name}: 알 수 없는 인자 {sorted(unknown)} (사용 가능: {sorted(by_arg)})")

        query: dict[str, str] = {}
        headers: dict[str, str] = {}
        if self.uses_api_key:
            if not api_key:
                raise TypeError(f"{self.name}: API Key가 필요합니다.")
            headers[API_KEY_HEADER] = api_key

        for param in self.params:
            value = kwargs.get(param.arg)
            if value is None:
                if param.required:
                    raise TypeError(f"{self.name}: 필수 인자 '{param.arg}' 가 없습니다. ({param.description})")
                continue
            (headers if param.location == "header" else query)[param.name] = _to_text(value)
        return query, headers


def _to_text(value: Any) -> str:
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()  # YYYY-MM-DD
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
