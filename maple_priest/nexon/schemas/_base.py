"""생성된 응답 모델의 공통 부모와 파싱 규칙.

파싱은 너그럽게 한다 (Nexon 응답이 스펙과 조금 달라도 봇이 멈추지 않게):
- 응답에 없거나 null 인 값 → None (목록은 빈 목록)
- 숫자/문자 형식이 조금 달라도 가능한 한 변환하고, 변환할 수 없으면 원래 값을 그대로 둔다
- 스펙에 없는 새 필드는 무시하되 raw 에 원본이 남는다
- 객체 자리에 객체가 아닌 값이 오는 등 구조가 다르면 ParseError
"""

import functools
import types
import typing
from dataclasses import dataclass, field, fields
from typing import Any, TypeVar

T = TypeVar("T", bound="ApiModel")


class ParseError(ValueError):
    pass


@dataclass(kw_only=True)
class ApiModel:
    raw: dict[str, Any] = field(default_factory=dict, repr=False, compare=False)
    """API가 돌려준 원본 dict (스펙에 없는 필드도 여기서 꺼낼 수 있다)."""

    @classmethod
    def from_dict(cls: type[T], data: Any, *, _path: str = "") -> T:
        path = _path or cls.__name__
        if not isinstance(data, dict):
            raise ParseError(f"{path}: 객체가 필요한데 {type(data).__name__} 가 왔습니다.")
        kwargs = {}
        for name, key, hint in _field_specs(cls):
            if key in data:
                kwargs[name] = _convert(data[key], hint, f"{path}.{key}")
        return cls(raw=data, **kwargs)


@functools.cache
def _field_specs(cls: type[ApiModel]) -> tuple[tuple[str, str, Any], ...]:
    hints = typing.get_type_hints(cls)
    return tuple(
        (f.name, f.metadata.get("key", f.name), hints[f.name])
        for f in fields(cls)
        if f.name != "raw"
    )


def _convert(value: Any, hint: Any, path: str) -> Any:
    origin = typing.get_origin(hint)

    # X | None
    if origin in (typing.Union, types.UnionType):
        if value is None:
            return None
        inner = [a for a in typing.get_args(hint) if a is not type(None)]
        return _convert(value, inner[0], path) if len(inner) == 1 else value

    # list[X]
    if origin is list:
        if value is None:
            return []
        if not isinstance(value, list):
            raise ParseError(f"{path}: 목록이 필요한데 {type(value).__name__} 가 왔습니다.")
        (item_hint,) = typing.get_args(hint)
        return [_convert(v, item_hint, f"{path}[{i}]") for i, v in enumerate(value)]

    if value is None:
        return None
    if isinstance(hint, type) and issubclass(hint, ApiModel):
        return hint.from_dict(value, _path=path)
    if hint is int:
        return _to_int(value)
    if hint is float:
        return _to_float(value)
    if hint is bool:
        return _to_bool(value)
    if hint is str:
        return value if isinstance(value, str) else str(value)
    return value


def _to_int(value: Any) -> Any:
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else value  # 소수가 오면 버리지 않고 그대로 둔다
    if isinstance(value, str):
        try:
            return int(value.replace(",", ""))
        except ValueError:
            return _to_float(value)
    return value


def _to_float(value: Any) -> Any:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value.replace(",", ""))
        except ValueError:
            return value
    return value


def _to_bool(value: Any) -> Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.lower() in ("true", "false"):
        return value.lower() == "true"
    if isinstance(value, (int, float)):
        return bool(value)
    return value
