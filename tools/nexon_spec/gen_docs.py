"""사람이 읽는 문서 생성: docs/nexon-openapi/maplestory/README.md + <분류>.md"""

import importlib.util

from .loader import Category, EndpointDef, FieldDef, ParamDef
from .paths import DOCS_DIR, NEXON_PKG_DIR


def _load_error_codes() -> dict:
    """오류 코드표는 봇 코드(maple_priest/nexon/errors.py)와 같은 것을 쓴다.

    패키지 전체를 import 하면 아직 생성 전인 endpoints.py 까지 불러오므로 파일만 따로 읽는다.
    """
    spec = importlib.util.spec_from_file_location("_nexon_errors", NEXON_PKG_DIR / "errors.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ERROR_CODES


ERROR_CODES = _load_error_codes()

BASE_URL = "https://open.api.nexon.com"
GENERATED_NOTICE = "> 이 문서는 `python -m tools.nexon_spec` 으로 자동 생성되었습니다. 직접 고치지 마세요."

# 예시 요청에 넣을 값
EXAMPLE_VALUES = {
    "ocid": "<ocid>",
    "date": "2026-01-01",
    "character_name": "캐릭터명",
    "guild_name": "길드명",
    "world_name": "스카니아",
    "oguild_id": "<oguild_id>",
    "notice_id": "<notice_id>",
    "replay_id": "<replay_id>",
    "count": "10",
    "cursor": "<cursor>",
    "page": "1",
    "page_no": "1",
}


def _md(text: str) -> str:
    """표 칸 안에 넣을 수 있게 줄바꿈/파이프 처리."""
    return text.replace("|", "\\|").replace("\n", "<br>").strip()


def _example_value(p: ParamDef) -> str:
    if p.name in EXAMPLE_VALUES:
        return EXAMPLE_VALUES[p.name]
    return p.enum[0] if p.enum else f"<{p.name}>"


def _anchor(e: EndpointDef) -> str:
    return e.const.lower()


def _params_table(e: EndpointDef) -> list[str]:
    rows = ["| 인자 (파이썬) | 요청 이름 | 위치 | 필수 | 설명 |", "| --- | --- | --- | --- | --- |"]
    if e.uses_api_key:
        rows.append("| (api_key) | `x-nxopen-api-key` | header | O | API Key |")
    for p in e.params:
        desc = _md(p.description)
        if p.enum:
            shown = ", ".join(f"`{v}`" for v in p.enum[:15]) + (f" 외 {len(p.enum) - 15}개" if len(p.enum) > 15 else "")
            desc += f"<br>허용 값: {shown}"
        rows.append(f"| `{p.arg}` | `{p.name}` | {p.location} | {'O' if p.required else ''} | {desc} |")
    return rows


def _examples(c: Category, e: EndpointDef) -> list[str]:
    args = [f"{p.arg}={_example_value(p)!r}" for p in e.params if p.required]
    optional = [p for p in e.params if not p.required]
    call = f"await bot.nexon.get(endpoints.{e.const}, {'api_key' if e.uses_api_key else 'None'}" + "".join(f", {a}" for a in args) + ")"
    query = "&".join(f"{p.name}={_example_value(p)}" for p in e.params if p.required and p.location == "query")
    headers = ['-H "x-nxopen-api-key: $NEXON_API_KEY"'] if e.uses_api_key else []
    headers += [f'-H "{p.name}: <{p.name}>"' for p in e.params if p.location == "header" and p.required]
    lines = [
        "```python",
        f"from maple_priest.nexon import endpoints",
        f"result = {call}  # → schemas.{c.slug}.{e.model}",
    ]
    if optional:
        lines.append(f"# 선택 인자: {', '.join(p.arg for p in optional)}")
    lines += [
        "```",
        "",
        "```bash",
        f"curl {' '.join(headers)} \"{BASE_URL}{e.path}{'?' + query if query else ''}\"",
        "```",
    ]
    return lines


def _field_tree(c: Category, fields: list[FieldDef], depth: int, expanded: set[str]) -> list[str]:
    """응답 필드를 트리로 펼친다. 같은 모델은 한 문서 블록 안에서 처음 한 번만 펼친다."""
    lines = []
    indent = "  " * depth
    for f in fields:
        desc_lines = [l.strip() for l in f.description.splitlines() if l.strip()]
        head = desc_lines[0] if desc_lines else ""
        example = f" (예: `{f.example}`)" if f.example else ""
        lines.append(f"{indent}- `{f.key}` *{f.doc_type}* — {head}{example}".rstrip(" —"))
        for extra in desc_lines[1:]:
            lines.append(f"{indent}  {extra}")
        if f.model:
            if f.model in expanded:
                lines.append(f"{indent}  - (구조는 위의 `{f.model}` 과 같음)")
            else:
                expanded.add(f.model)
                lines += _field_tree(c, c.models[f.model].fields, depth + 1, expanded)
    return lines


def generate_category_doc(c: Category) -> str:
    out = [f"# 메이플스토리 {c.title}", "", GENERATED_NOTICE, "",
           f"- 원본 스펙: [specs/{c.file}](specs/{c.file}) (출처: {c.source_url})",
           f"- 응답 모델 코드: `maple_priest/nexon/schemas/{c.slug}.py`", ""]
    if c.info_description:
        out += ["## 공통 안내", "", c.info_description, ""]
    out += ["## 목록", "", "| 상수 | 요청 | 설명 | 응답 모델 |", "| --- | --- | --- | --- |"]
    out += [f"| [`{e.const}`](#{_anchor(e)}) | `{e.method} {e.path}` | {_md(e.summary)} | `{e.model}` |" for e in c.endpoints]
    for e in c.endpoints:
        out += ["", f'<a id="{_anchor(e)}"></a>', f"## {e.summary} — `{e.const}`", "",
                f"`{e.method} {BASE_URL}{e.path}` · 응답: `schemas.{c.slug}.{e.model}`", ""]
        if e.description:
            out += [e.description, ""]
        out += ["### 파라미터", ""] + _params_table(e) + ["", "### 요청 예시", ""] + _examples(c, e)
        out += ["", f"### 응답 필드 (`{e.model}`)", ""] + _field_tree(c, c.models[e.model].fields, 0, {e.model})
    return "\n".join(out) + "\n"


def generate_index(categories: list[Category], manifest: dict) -> str:
    out = ["# Nexon Open API — 메이플스토리", "", GENERATED_NOTICE, "",
           f"- 출처: {manifest['docs_page']}",
           f"- 스펙 받은 시각 (UTC): {manifest['fetched_at']}",
           f"- 기본 주소: `{BASE_URL}`",
           "- 인증: 요청 헤더 `x-nxopen-api-key: <API Key>` (이 봇에서는 사용자에게 입력받은 Key 사용)",
           "", "## 봇 코드에서 쓰는 법", "",
           "```python",
           "from maple_priest.nexon import endpoints, NexonAPIError",
           "",
           "try:",
           "    ocid = await bot.nexon.get_ocid(api_key, \"캐릭터명\")",
           "    basic = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)",
           "    print(basic.character_level, basic.world_name)   # 타입이 있는 객체로 파싱됨",
           "    print(basic.raw)                                  # 원본 응답 dict",
           "except NexonAPIError as e:",
           "    await interaction.followup.send(e.user_message)  # 사용자용 한국어 안내",
           "```",
           "", "- 인자 이름이 틀리거나 필수 인자가 빠지면 요청 전에 `TypeError` 가 납니다.",
           "- 날짜 인자(`date`)에는 `\"YYYY-MM-DD\"` 문자열이나 `datetime.date` 를 넣을 수 있습니다.",
           "- 응답에 없거나 null 인 값은 `None`, 목록은 빈 목록이 됩니다. 스펙에 없는 새 필드는 `raw` 에서 꺼냅니다.",
           "", "## 분류", "", "| 분류 | 문서 | 엔드포인트 수 | 원본 |", "| --- | --- | --- | --- |"]
    out += [f"| {c.title} | [{c.slug}.md]({c.slug}.md) | {len(c.endpoints)} | [specs/{c.file}](specs/{c.file}) |" for c in categories]
    out += ["", "## 전체 엔드포인트", "", "| 상수 | 요청 | 설명 |", "| --- | --- | --- |"]
    out += [f"| [`{e.const}`]({c.slug}.md#{_anchor(e)}) | `{e.method} {e.path}` | {_md(e.summary)} |" for c in categories for e in c.endpoints]
    out += ["", "## 오류 코드", "", "출처: https://openapi.nexon.com/ko/guide/request-api/", "",
            "오류 응답 형식: `{\"error\": {\"name\": \"OPENAPI00005\", \"message\": \"...\"}}`", "",
            "| 코드 | HTTP | 응답명 | 설명 | 봇 안내 문구 |", "| --- | --- | --- | --- | --- |"]
    out += [f"| `{code}` | {e.status} | {e.name} | {e.description} | {e.user_message} |" for code, e in ERROR_CODES.items()]
    out += ["", "## 스펙 갱신", "", "```bash", "pip install -r requirements-dev.txt",
            "python -m tools.nexon_spec            # 최신 스펙 내려받기 + 문서/코드 다시 생성",
            "python -m tools.nexon_spec --offline  # 저장된 스펙으로 다시 생성만", "```"]
    return "\n".join(out) + "\n"


def write_docs(categories: list[Category], manifest: dict) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    keep = {"README.md"} | {f"{c.slug}.md" for c in categories}
    for old in DOCS_DIR.glob("*.md"):
        if old.name not in keep:
            old.unlink()
    for c in categories:
        (DOCS_DIR / f"{c.slug}.md").write_text(generate_category_doc(c), encoding="utf-8")
        print(f"  생성: docs/nexon-openapi/maplestory/{c.slug}.md")
    (DOCS_DIR / "README.md").write_text(generate_index(categories, manifest), encoding="utf-8")
    print("  생성: docs/nexon-openapi/maplestory/README.md")
