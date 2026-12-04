"""Nexon Open API 오류.

오류 코드표 출처: https://openapi.nexon.com/ko/guide/request-api/ (에러 코드)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ErrorCode:
    status: int        # HTTP 상태 코드
    name: str          # 응답명
    description: str   # 공식 설명
    user_message: str  # 디스코드 사용자에게 보여줄 안내


ERROR_CODES: dict[str, ErrorCode] = {
    "OPENAPI00001": ErrorCode(500, "Internal Server Error", "서버 내부 오류",
                              "Nexon Open API 서버에 오류가 발생했습니다. 잠시 후 다시 시도하세요."),
    "OPENAPI00002": ErrorCode(403, "Forbidden", "권한이 없는 경우",
                              "이 API Key로는 접근할 수 없습니다. Key의 권한을 확인하세요."),
    "OPENAPI00003": ErrorCode(400, "Bad Request", "유효하지 않은 식별자",
                              "존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요."),
    "OPENAPI00004": ErrorCode(400, "Bad Request", "파라미터 누락 또는 유효하지 않음",
                              "존재하지 않는 캐릭터입니다. 캐릭터명을 확인하세요."),
    "OPENAPI00005": ErrorCode(400, "Bad Request", "유효하지 않은 API KEY",
                              "API Key가 올바르지 않습니다. Nexon Open API에서 발급받은 Key를 확인하세요."),
    "OPENAPI00006": ErrorCode(400, "Bad Request", "유효하지 않은 게임 또는 API PATH",
                              "잘못된 API 요청입니다. 관리자에게 문의하세요."),
    "OPENAPI00007": ErrorCode(429, "Too Many Requests", "API 호출량 초과",
                              "API 호출이 너무 많습니다. 잠시 후 다시 시도하세요."),
    "OPENAPI00009": ErrorCode(400, "Bad Request", "데이터 준비 중",
                              "데이터가 아직 준비되지 않았습니다. 잠시 후 다시 시도하세요."),
    "OPENAPI00010": ErrorCode(400, "Bad Request", "게임 점검 중",
                              "게임 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요."),
    "OPENAPI00011": ErrorCode(503, "Service Unavailable", "API 점검 중",
                              "Nexon Open API 점검 중입니다. 점검이 끝난 뒤 다시 시도하세요."),
}

# 봇 내부에서 쓰는 코드 (Nexon 공식 코드 아님)
CONNECTION_ERROR = "CONNECTION"  # 연결 실패, 시간 초과
PARSE_ERROR = "PARSE"            # 응답 형식이 스펙과 다름


class NexonAPIError(Exception):
    def __init__(self, status: int, code: str | None, message: str) -> None:
        super().__init__(f"[{status}] {code}: {message}")
        self.status = status
        self.code = code
        self.message = message

    @property
    def user_message(self) -> str:
        if self.code in ERROR_CODES:
            return ERROR_CODES[self.code].user_message
        if self.code == CONNECTION_ERROR:
            return "Nexon Open API에 연결하지 못했습니다. 잠시 후 다시 시도하세요."
        return f"Nexon Open API 호출에 실패했습니다. ({self.code or self.status})"
