"""YAML 스펙을 읽어 문서/코드 생성에 쓰는 중간 형태로 정리한다.

스펙에서 쓰는 형식: object(properties), array(items), $ref, string, number(int32/int64 → 정수), integer, boolean.
- 이름 있는 스키마($ref)는 그 이름을 그대로 모델 이름으로 쓴다 (예: CharacterBasic)
- 이름 없는 안쪽 객체는 "부모 모델 이름 + 필드 이름" 으로 이름을 붙인다
  (예: CharacterItemEquipment.item_equipment 의 항목 → CharacterItemEquipmentItemEquipment)
- 같은 분류 안에서 구조(필드 이름과 타입)가 똑같은 안쪽 객체는 처음 만든 모델을 다시 쓴다
  (예: item_equipment, item_equipment_preset_1~3 의 항목은 모두 같은 클래스)
"""

import json
import keyword
from dataclasses import dataclass, field

import yaml

from .paths import SPECS_DIR

API_KEY_HEADER = "x-nxopen-api-key"
PATH_PREFIX = "/maplestory/"


@dataclass
class FieldDef:
    name: str              # 파이썬 이름
    key: str               # 응답 JSON 키
    py_type: str           # 예: "str | None", "list[Foo]"
    doc_type: str          # 문서용 예: "string", "integer", "Foo[]"
    description: str
    example: str | None
    model: str | None      # 안쪽 모델 이름 (객체/객체 목록일 때)
    is_list: bool


@dataclass
class ModelDef:
    name: str
    description: str
    fields: list[FieldDef]


@dataclass
class ParamDef:
    name: str
    arg: str
    location: str
    required: bool
    description: str
    enum: list[str]


@dataclass
class EndpointDef:
    const: str             # 예: CHARACTER_BASIC
    path: str
    method: str
    tag: str
    summary: str
    description: str
    params: list[ParamDef]
    model: str             # 200 응답 모델 이름
    uses_api_key: bool


@dataclass
class Category:
    id: int
    slug: str
    title: str
    file: str
    source_url: str
    info_description: str
    endpoints: list[EndpointDef] = field(default_factory=list)
    models: dict[str, ModelDef] = field(default_factory=dict)  # 생성 순서 유지


def camel(snake: str) -> str:
    return "".join(part[:1].upper() + part[1:] for part in snake.replace("-", "_").split("_") if part)


# 모델 속성 이름으로 쓰면 안 되는 이름 (클래스 안에서 타입 이름/공통 속성을 가려 버림)
# 예: 장비 옵션의 STR/INT 스탯 키 "str", "int" → 속성 str_, int_ (응답 키는 그대로 매핑)
RESERVED_NAMES = {"str", "int", "float", "bool", "list", "dict", "field", "raw", "from_dict"}


def py_identifier(name: str) -> str:
    ident = name.replace("-", "_")
    return ident + "_" if keyword.iskeyword(ident) or ident in RESERVED_NAMES else ident


def endpoint_const(path: str) -> str:
    rest = path.removeprefix(PATH_PREFIX).removeprefix("v1/")
    return rest.replace("/", "_").replace("-", "_").upper()


def _text(value) -> str:
    return (value or "").strip() if isinstance(value, str) else ""


def _shape(schema) -> str:
    """설명/예시를 뺀 구조만으로 만든 비교용 키."""
    def strip(o):
        if isinstance(o, dict):
            return {k: strip(v) for k, v in o.items() if k not in ("description", "example")}
        if isinstance(o, list):
            return [strip(v) for v in o]
        return o
    return json.dumps(strip(schema), sort_keys=True, ensure_ascii=False)


class _ModelBuilder:
    def __init__(self, category: Category, components: dict) -> None:
        self.category = category
        self.components = components
        self.shapes: dict[str, str] = {}  # 구조 키 → 이미 만든 안쪽 모델 이름

    def from_ref(self, ref: str) -> str:
        name = ref.rsplit("/", 1)[-1]
        if name not in self.category.models:
            self.build(name, self.components[name], self.components[name].get("description", ""))
        return name

    def build(self, name: str, schema: dict, description: str) -> str:
        if name in self.category.models:
            raise ValueError(f"모델 이름 충돌: {name}")
        model = ModelDef(name=name, description=_text(description), fields=[])
        self.category.models[name] = model  # 먼저 등록해 순환 참조를 막는다
        for key, prop in (schema.get("properties") or {}).items():
            model.fields.append(self.field(name, key, prop))
        return name

    def resolve(self, owner: str, key: str, prop: dict) -> tuple[str, str, str | None, bool]:
        """(py 기본 타입, 문서 타입, 안쪽 모델, 목록 여부)"""
        if "$ref" in prop:
            name = self.from_ref(prop["$ref"])
            return name, name, name, False
        kind = prop.get("type")
        if kind == "array":
            inner_py, inner_doc, inner_model, _ = self.resolve(owner, key, prop.get("items") or {})
            return f"list[{inner_py}]", f"{inner_doc}[]", inner_model, True
        if kind == "object" or "properties" in prop:
            shape = _shape(prop)
            name = self.shapes.get(shape)
            if name is None:
                name = self.build(owner + camel(key), prop, prop.get("description", ""))
                self.shapes[shape] = name
            return name, name, name, False
        if kind == "integer":
            return "int", "integer", None, False
        if kind == "number":
            return ("int", "integer", None, False) if prop.get("format") in ("int32", "int64") else ("float", "number", None, False)
        if kind == "boolean":
            return "bool", "boolean", None, False
        return "str", "string", None, False

    def field(self, owner: str, key: str, prop: dict) -> FieldDef:
        py, doc, model, is_list = self.resolve(owner, key, prop)
        example = prop.get("example")
        return FieldDef(
            name=py_identifier(key),
            key=key,
            py_type=py if is_list else f"{py} | None",
            doc_type=doc,
            description=_text(prop.get("description")) or _text((prop.get("items") or {}).get("description")),
            example=None if example is None else str(example),
            model=model,
            is_list=is_list,
        )


def load_category(meta: dict) -> Category:
    spec = yaml.safe_load((SPECS_DIR / meta["file"]).read_text(encoding="utf-8"))
    category = Category(
        id=meta["id"], slug=meta["slug"], title=meta["title"], file=meta["file"],
        source_url=meta["source_url"], info_description=_text(spec.get("info", {}).get("description")),
    )
    builder = _ModelBuilder(category, spec.get("components", {}).get("schemas", {}))

    for path, item in spec.get("paths", {}).items():
        for method, op in item.items():
            params, uses_api_key = [], False
            for p in op.get("parameters", []):
                if p["name"] == API_KEY_HEADER:
                    uses_api_key = True
                    continue
                params.append(ParamDef(
                    name=p["name"], arg=py_identifier(p["name"]), location=p.get("in", "query"),
                    required=bool(p.get("required")), description=_text(p.get("description")),
                    enum=[str(v) for v in (p.get("schema") or {}).get("enum", [])],
                ))
            ok_schema = op["responses"]["200"]["content"]["application/json"]["schema"]
            model = builder.from_ref(ok_schema["$ref"]) if "$ref" in ok_schema else builder.build(
                camel(endpoint_const(path).lower()), ok_schema, op.get("summary", "")
            )
            if not category.models[model].description:
                category.models[model].description = f"{_text(op.get('summary'))} 응답 ({path})"
            category.endpoints.append(EndpointDef(
                const=endpoint_const(path), path=path, method=method.upper(),
                tag=(op.get("tags") or [""])[0], summary=_text(op.get("summary")),
                description=_text(op.get("description")), params=params, model=model, uses_api_key=uses_api_key,
            ))
    return category


def load_all(manifest: dict) -> list[Category]:
    categories = [load_category(meta) for meta in manifest["categories"]]
    consts = [e.const for c in categories for e in c.endpoints]
    duplicates = {c for c in consts if consts.count(c) > 1}
    if duplicates:
        raise ValueError(f"엔드포인트 상수 이름 충돌: {duplicates}")
    return categories
