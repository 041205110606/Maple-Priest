"""Nexon Open API (https://open.api.nexon.com) 호출.

- client.py      NexonClient: get(엔드포인트, API Key, **인자) → 응답 모델
- endpoints.py   모든 메이플스토리 엔드포인트 상수 (자동 생성)
- schemas/       응답 모델 (자동 생성, 분류별)
- spec.py        엔드포인트/파라미터 정의 형식
- errors.py      오류 코드와 사용자 안내 문구

API 문서: docs/nexon-openapi/maplestory/README.md
"""

from . import endpoints, schemas
from .client import NexonClient
from .errors import NexonAPIError
from .schemas.character import CharacterBasic

__all__ = ["CharacterBasic", "NexonAPIError", "NexonClient", "endpoints", "schemas"]
