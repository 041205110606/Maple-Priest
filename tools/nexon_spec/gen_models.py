"""응답 모델(maple_priest/nexon/schemas/<분류>.py)과 엔드포인트 목록(endpoints.py) 생성."""

from .loader import Category, ModelDef
from .paths import ENDPOINTS_FILE, SCHEMAS_DIR

GENERATED_NOTICE = "이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요."
COMMENT_MAX = 110


def _first_line(text: str, limit: int = COMMENT_MAX) -> str:
    line = text.strip().splitlines()[0].strip() if text.strip() else ""
    line = line.lstrip("-* ").replace("<br>", " ")
    return line if len(line) <= limit else line[: limit - 1] + "…"


def _docstring(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')


def _model_code(model: ModelDef) -> str:
    lines = ["@dataclass(kw_only=True)", f"class {model.name}(ApiModel):"]
    doc = _first_line(model.description, 200)
    lines.append(f'    """{_docstring(doc)}"""' if doc else f'    """{model.name}"""')
    for f in model.fields:
        if f.is_list:
            default = "field(default_factory=list" + (f', metadata={{"key": {f.key!r}}}' if f.name != f.key else "") + ")"
        else:
            default = f'field(default=None, metadata={{"key": {f.key!r}}})' if f.name != f.key else "None"
        comment = _first_line(f.description)
        lines.append(f"    {f.name}: {f.py_type} = {default}" + (f"  # {comment}" if comment else ""))
    return "\n".join(lines)


def generate_schema_module(category: Category) -> str:
    response_models = sorted({e.model for e in category.endpoints})
    header = f'''"""메이플스토리 {category.title} 응답 모델.

{GENERATED_NOTICE}
원본 스펙: docs/nexon-openapi/maplestory/specs/{category.file}
문서: docs/nexon-openapi/maplestory/{category.slug}.md

엔드포인트 응답 모델: {", ".join(response_models)}
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ._base import ApiModel
'''
    body = "\n\n\n".join(_model_code(m) for m in category.models.values())
    names = ", ".join(repr(n) for n in category.models)
    return f"{header}\n__all__ = [{names}]\n\n\n{body}\n"


def generate_schemas_init(categories: list[Category]) -> str:
    imports = "\n".join(f"from . import {c.slug}" for c in categories)
    names = ", ".join(repr(c.slug) for c in categories)
    return f'''"""메이플스토리 API 응답 모델 (분류별 모듈).

{GENERATED_NOTICE}
사용 예: from maple_priest.nexon.schemas import character → character.CharacterBasic
"""

from ._base import ApiModel, ParseError
{imports}

__all__ = ["ApiModel", "ParseError", {names}]
'''


def generate_endpoints(categories: list[Category]) -> str:
    out = [f'''"""메이플스토리 API 엔드포인트 목록.

{GENERATED_NOTICE}
사용 예:
    from maple_priest.nexon import endpoints
    basic = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
    # basic 은 schemas.character.CharacterBasic

각 엔드포인트의 파라미터·응답 필드 설명: docs/nexon-openapi/maplestory/
"""

from .schemas import {", ".join(c.slug for c in categories)}
from .spec import Endpoint, Param
''']
    all_names = []
    for c in categories:
        out.append(f"\n# ── {c.title} ({c.slug}) " + "─" * max(0, 60 - len(c.title) - len(c.slug)))
        for e in c.endpoints:
            all_names.append(e.const)
            params = "".join(
                f"\n        Param({p.name!r}, {p.arg!r}, {p.location!r}, {p.required!r}, {p.description!r}"
                + (f", enum={tuple(p.enum)!r}" if p.enum else "") + "),"
                for p in e.params
            )
            out.append(
                f"\n{e.const}: Endpoint[{c.slug}.{e.model}] = Endpoint(\n"
                f"    name={e.const!r},\n"
                f"    path={e.path!r},\n"
                f"    category={c.slug!r},\n"
                f"    summary={e.summary!r},\n"
                f"    model={c.slug}.{e.model},\n"
                f"    params=({params}\n    ),\n"
                + ("" if e.uses_api_key else "    uses_api_key=False,\n")
                + ")\n"
            )
    out.append("\nALL: tuple[Endpoint, ...] = (\n" + "".join(f"    {n},\n" for n in all_names) + ")\n")
    out.append("BY_PATH: dict[str, Endpoint] = {e.path: e for e in ALL}\n")
    return "".join(out)


def write_code(categories: list[Category]) -> None:
    SCHEMAS_DIR.mkdir(parents=True, exist_ok=True)
    keep = {"__init__.py", "_base.py"} | {f"{c.slug}.py" for c in categories}
    for old in SCHEMAS_DIR.glob("*.py"):
        if old.name not in keep:
            old.unlink()  # 없어진 분류의 생성 파일 정리
    for c in categories:
        (SCHEMAS_DIR / f"{c.slug}.py").write_text(generate_schema_module(c), encoding="utf-8")
        print(f"  생성: maple_priest/nexon/schemas/{c.slug}.py (모델 {len(c.models)}개)")
    (SCHEMAS_DIR / "__init__.py").write_text(generate_schemas_init(categories), encoding="utf-8")
    ENDPOINTS_FILE.write_text(generate_endpoints(categories), encoding="utf-8")
    print(f"  생성: maple_priest/nexon/endpoints.py (엔드포인트 {sum(len(c.endpoints) for c in categories)}개)")
