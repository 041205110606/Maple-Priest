"""Nexon Open API 클라이언트.

API Key는 봇 설정이 아니라 사용자마다 입력받은 Key를 호출할 때마다 넘겨서 쓴다.
"""

import aiohttp

from .models import CharacterBasic

BASE_URL = "https://open.api.nexon.com"

# Nexon Open API 오류 코드 → 사용자에게 보여줄 안내
ERROR_MESSAGES = {
    "OPENAPI00002": "이 API Key로는 접근할 수 없습니다. Key의 권한을 확인하세요.",
    "OPENAPI00003": "존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요.",
    "OPENAPI00004": "존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요.",
    "OPENAPI00005": "API Key가 올바르지 않습니다. Nexon Open API에서 발급받은 Key를 확인하세요.",
    "OPENAPI00007": "API 호출이 너무 많습니다. 잠시 후 다시 시도하세요.",
    "OPENAPI00009": "데이터가 아직 준비되지 않았습니다. 잠시 후 다시 시도하세요.",
    "OPENAPI00010": "게임 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요.",
    "OPENAPI00011": "Nexon Open API 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요.",
}


class NexonAPIError(Exception):
    def __init__(self, status: int, code: str | None, message: str) -> None:
        super().__init__(f"[{status}] {code}: {message}")
        self.status = status
        self.code = code
        self.message = message

    @property
    def user_message(self) -> str:
        if self.code in ERROR_MESSAGES:
            return ERROR_MESSAGES[self.code]
        return f"Nexon Open API 호출에 실패했습니다. ({self.code or self.status})"


class NexonClient:
    def __init__(self, session: aiohttp.ClientSession) -> None:
        self.session = session

    async def _get(self, path: str, api_key: str, params: dict[str, str]) -> dict:
        try:
            async with self.session.get(
                BASE_URL + path,
                params=params,
                headers={"x-nxopen-api-key": api_key},
                timeout=aiohttp.ClientTimeout(total=10),
            ) as resp:
                data = await resp.json(content_type=None)
                if resp.status != 200:
                    error = (data or {}).get("error", {}) if isinstance(data, dict) else {}
                    raise NexonAPIError(resp.status, error.get("name"), error.get("message", ""))
                return data
        except (aiohttp.ClientError, TimeoutError) as e:
            raise NexonAPIError(0, None, f"연결 실패: {e}") from e

    async def get_ocid(self, api_key: str, character_name: str) -> str:
        """캐릭터명으로 캐릭터 식별자(ocid)를 조회한다. Key와 캐릭터명 확인도 겸한다."""
        data = await self._get("/maplestory/v1/id", api_key, {"character_name": character_name})
        ocid = data.get("ocid")
        if not ocid:
            raise NexonAPIError(400, "OPENAPI00004", "ocid 없음")  # 존재하지 않는 캐릭터
        return ocid

    async def get_character_basic(self, api_key: str, ocid: str) -> CharacterBasic:
        """캐릭터 기본 정보 (이름, 월드, 직업, 레벨, 이미지, 길드)."""
        data = await self._get("/maplestory/v1/character/basic", api_key, {"ocid": ocid})
        return CharacterBasic.from_api(data)
