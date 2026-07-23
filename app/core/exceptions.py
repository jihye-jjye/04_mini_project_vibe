"""서비스 계층 오류를 HTTP 오류로 바꾸기 위한 예외 클래스입니다."""


class ResourceNotFoundError(Exception):
    """조회·수정·삭제 대상이 존재하지 않을 때 사용합니다."""


class ExternalServiceError(Exception):
    """Supabase 또는 Gemini 같은 외부 서비스 호출이 실패했을 때 사용합니다."""

