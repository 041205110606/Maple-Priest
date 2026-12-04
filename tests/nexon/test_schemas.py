"""생성된 응답 모델이 스펙대로 된 응답을 빠짐없이 파싱하는지 확인한다.

스펙(YAML)의 응답 스키마로 가짜 응답을 만들어 56개 엔드포인트 모두에 넣어 본다.
"""

import dataclasses

import pytest
import yaml

from maple_priest.nexon import endpoints
from maple_priest.nexon.schemas import ApiModel, ParseError, character
from tools.nexon_spec.fetch import load_manifest
from tools.nexon_spec.paths import SPECS_DIR


def _load_specs() -> dict[str, dict]:
    return {
        c["slug"]: yaml.safe_load((SPECS_DIR / c["file"]).read_text(encoding="utf-8"))
        for c in load_manifest()["categories"]
    }


SPECS = _load_specs()


def _sample(schema: dict, components: dict, depth: int = 0):
    """스키마 모양 그대로의 가짜 값 (목록은 항목 2개)."""
    if "$ref" in schema:
        return _sample(components[schema["$ref"].rsplit("/", 1)[-1]], components, depth)
    kind = schema.get("type")
    if kind == "array":
        return [_sample(schema.get("items") or {}, components, depth + 1) for _ in range(2)]
    if kind == "object" or "properties" in schema:
        return {k: _sample(v, components, depth + 1) for k, v in (schema.get("properties") or {}).items()}
    if kind == "integer" or (kind == "number" and schema.get("format") in ("int32", "int64")):
        return 7
    if kind == "number":
        return 1.5
    if kind == "boolean":
        return True
    return "text"


def _assert_parsed(model: ApiModel, data: dict, path: str) -> None:
    """data 의 모든 키가 모델 속성으로 들어갔고, 안쪽 객체도 모델로 바뀌었는지 재귀 확인."""
    assert isinstance(model, ApiModel), path
    key_to_attr = {f.metadata.get("key", f.name): f.name for f in dataclasses.fields(model)}
    for key, value in data.items():
        assert key in key_to_attr, f"{path}.{key} 가 모델에 없습니다"
        parsed = getattr(model, key_to_attr[key])
        if isinstance(value, dict):
            _assert_parsed(parsed, value, f"{path}.{key}")
        elif isinstance(value, list):
            assert isinstance(parsed, list) and len(parsed) == len(value), f"{path}.{key}"
            for i, (p, v) in enumerate(zip(parsed, value)):
                if isinstance(v, dict):
                    _assert_parsed(p, v, f"{path}.{key}[{i}]")
        else:
            assert parsed == value, f"{path}.{key}: {parsed!r} != {value!r}"


@pytest.mark.parametrize("endpoint", endpoints.ALL, ids=lambda e: e.name)
def test_every_endpoint_parses_spec_shaped_response(endpoint):
    spec = SPECS[endpoint.category]
    op = spec["paths"][endpoint.path]["get"]
    schema = op["responses"]["200"]["content"]["application/json"]["schema"]
    data = _sample(schema, spec["components"]["schemas"])

    result = endpoint.model.from_dict(data)

    assert isinstance(result, endpoint.model)
    assert result.raw is data
    _assert_parsed(result, data, endpoint.name)


def test_endpoint_count_matches_specs():
    assert len(endpoints.ALL) == sum(len(s["paths"]) for s in SPECS.values())


def test_missing_and_null_values_become_none_or_empty_list():
    item = character.CharacterItemEquipment.from_dict({"date": None, "item_equipment": None})
    assert item.date is None and item.character_class is None
    assert item.item_equipment == [] and item.item_equipment_preset_1 == []
    assert item.title is None


def test_lenient_number_and_text_conversion():
    basic = character.CharacterBasic.from_dict({"character_level": "275", "character_exp": 1.0, "character_name": 123})
    assert basic.character_level == 275
    assert basic.character_exp == 1
    assert basic.character_name == "123"
    # 소수는 버리지 않고 그대로 둔다
    assert character.CharacterBasic.from_dict({"character_level": 2.5}).character_level == 2.5


def test_unknown_fields_are_kept_in_raw():
    basic = character.CharacterBasic.from_dict({"character_name": "사제", "new_field": 1})
    assert basic.raw["new_field"] == 1
    assert not hasattr(basic, "new_field")


def test_wrong_structure_raises_parse_error():
    with pytest.raises(ParseError, match=r"item_equipment"):
        character.CharacterItemEquipment.from_dict({"item_equipment": {"not": "a list"}})
    with pytest.raises(ParseError):
        character.CharacterBasic.from_dict(["not", "an", "object"])
