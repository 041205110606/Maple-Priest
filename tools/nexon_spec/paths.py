"""생성기가 읽고 쓰는 경로."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

DOCS_DIR = ROOT_DIR / "docs" / "nexon-openapi" / "maplestory"  # 사람이 읽는 문서
SPECS_DIR = DOCS_DIR / "specs"                                  # 넥슨 원본 YAML
MANIFEST_FILE = SPECS_DIR / "manifest.json"                     # 분류 목록, 출처, 받은 시각

NEXON_PKG_DIR = ROOT_DIR / "maple_priest" / "nexon"
SCHEMAS_DIR = NEXON_PKG_DIR / "schemas"                         # 생성: 응답 모델
ENDPOINTS_FILE = NEXON_PKG_DIR / "endpoints.py"                 # 생성: 엔드포인트 목록
