"""Google Gemini 호출을 담당하는 서비스 계층입니다."""

from google import genai

from app.core.config import get_optional_env, get_required_env
from app.core.exceptions import ExternalServiceError
from app.schemas.chat_schema import ChatRequest, ChatResponse


def call_gemini(chat_request: ChatRequest) -> ChatResponse:
    """사용자 질문을 Gemini에 전달하고 텍스트 답변만 반환합니다."""
    try:
        client = genai.Client(api_key=get_required_env("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model=get_optional_env("GEMINI_MODEL", "gemini-2.5-flash-lite"),
            contents=chat_request.prompt,
        )
    except Exception as error:
        raise ExternalServiceError("Gemini 응답을 생성하지 못했습니다.") from error
    answer = (response.text or "").strip()
    if not answer:
        raise ExternalServiceError("Gemini가 비어 있는 응답을 반환했습니다.")
    return ChatResponse(answer=answer)

