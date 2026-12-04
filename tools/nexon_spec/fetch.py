"""넥슨 오픈 API 사이트에서 메이플스토리 스펙(YAML) 내려받기.

문서 페이지(https://openapi.nexon.com/ko/game/maplestory/)는 Next.js 로 만들어져 있어,
페이지 안의 __NEXT_DATA__ JSON 에 분류별 YAML 파일 주소가 들어 있다.
"""

import json
import re
import urllib.request
from datetime import datetime, timezone

from .paths import MANIFEST_FILE, SPECS_DIR

DOCS_PAGE_URL = "https://openapi.nexon.com/ko/game/maplestory/"
USER_AGENT = "maple-priest-spec-fetcher"

# 넥슨 분류 ID → 파일/모듈 이름. 새 분류가 생기면 category_<ID> 로 저장되니 여기에 이름을 추가한다.
CATEGORY_SLUGS = {
    14: "character",        # 캐릭터 정보 조회
    15: "union",            # 유니온 정보 조회
    16: "guild",            # 길드 정보 조회
    17: "history",          # 확률 정보 조회
    18: "ranking",          # 랭킹 정보 조회
    24: "notice",           # 공지 정보 조회
    55: "battle_practice",  # 연무장 정보 조회
    57: "scheduler",        # 스케줄러 정보 조회
}


def _get(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def fetch_categories() -> list[dict]:
    html = _get(DOCS_PAGE_URL).decode("utf-8")
    match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S)
    if not match:
        raise RuntimeError("문서 페이지에서 __NEXT_DATA__ 를 찾지 못했습니다. 사이트 구조가 바뀌었을 수 있습니다.")
    page = json.loads(match.group(1))["props"]["pageProps"]

    categories = []
    for category in page["categoryResult"]:
        language = next((l for l in category["language"] if l["code"] == "ko"), None)
        if not language or not category.get("isVisible", True):
            continue
        slug = CATEGORY_SLUGS.get(category["id"])
        if slug is None:
            slug = f"category_{category['id']}"
            print(f"  ! 새 분류 발견: {category['categoryName']} (ID {category['id']}) → {slug}. fetch.py 의 CATEGORY_SLUGS 에 이름을 추가하세요.")
        categories.append({
            "id": category["id"],
            "slug": slug,
            "title": category["categoryName"],
            "order": category["ordering"],
            "source_url": language["fileUrl"],
            "file": f"{slug}.yaml",
        })
    categories.sort(key=lambda c: (c["order"], c["id"]))
    return categories


def download_specs() -> list[dict]:
    """모든 분류의 YAML 을 SPECS_DIR 에 저장하고 manifest 를 돌려준다."""
    SPECS_DIR.mkdir(parents=True, exist_ok=True)
    categories = fetch_categories()
    for category in categories:
        data = _get(category["source_url"])
        (SPECS_DIR / category["file"]).write_bytes(data)
        print(f"  받음: {category['title']} → specs/{category['file']} ({len(data):,} bytes)")

    manifest = {
        "docs_page": DOCS_PAGE_URL,
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "categories": categories,
    }
    MANIFEST_FILE.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return categories


def load_manifest() -> dict:
    return json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
