"""Nexon Open API 클라이언트.

API Key는 봇 설정이 아니라 사용자마다 입력받은 Key를 호출할 때마다 넘겨서 쓴다.
모든 엔드포인트는 endpoints.py 의 상수로 부른다:

    basic = await client.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
"""

from typing import Any, TypeVar

import aiohttp

from . import endpoints
from .errors import CONNECTION_ERROR, PARSE_ERROR, NexonAPIError
from .schemas import ApiModel, ParseError
from .schemas.character import CharacterBasic
from .spec import Endpoint

BASE_URL = "https://open.api.nexon.com"
TIMEOUT = aiohttp.ClientTimeout(total=10)

M = TypeVar("M", bound=ApiModel)


class NexonClient:
    def __init__(self, session: aiohttp.ClientSession) -> None:
        self.session = session

    async def get(self, endpoint: Endpoint[M], api_key: str | None, /, **params: Any) -> M:
        """엔드포인트를 호출하고 응답을 모델로 파싱한다.

        인자가 틀리면 TypeError (코드 실수), API/연결/파싱 실패는 NexonAPIError.
        """
        query, headers = endpoint.build_request(api_key, params)
        data = await self._request(endpoint.path, query, headers)
        try:
            return endpoint.model.from_dict(data)
        except ParseError as e:
            raise NexonAPIError(200, PARSE_ERROR, f"{endpoint.name} 응답 파싱 실패: {e}") from e

    async def _request(self, path: str, query: dict[str, str], headers: dict[str, str]) -> Any:
        try:
            async with self.session.get(BASE_URL + path, params=query, headers=headers, timeout=TIMEOUT) as resp:
                try:
                    data = await resp.json(content_type=None)
                except ValueError:
                    data = None
                if resp.status != 200:
                    error = data.get("error", {}) if isinstance(data, dict) else {}
                    raise NexonAPIError(resp.status, error.get("name"), error.get("message", ""))
                return data
        except (aiohttp.ClientError, TimeoutError) as e:
            raise NexonAPIError(0, CONNECTION_ERROR, f"연결 실패: {e}") from e

    # ── 자주 쓰는 호출 ─────────────────────────────────────────

    async def get_ocid(self, api_key: str, character_name: str) -> str:
        """캐릭터명으로 캐릭터 식별자(ocid)를 조회한다. Key와 캐릭터명 확인도 겸한다."""
        result = await self.get(endpoints.ID, api_key, character_name=character_name)
        if not result.ocid:
            raise NexonAPIError(400, "OPENAPI00004", "ocid 없음")  # 존재하지 않는 캐릭터
        return result.ocid

    async def get_character_basic(self, api_key: str, ocid: str) -> CharacterBasic:
        """캐릭터 기본 정보 (이름, 월드, 직업, 레벨, 이미지, 길드 등)."""
        return await self.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
