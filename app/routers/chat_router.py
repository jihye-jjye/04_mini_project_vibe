"""Gemini 채팅 HTTP 엔드포인트입니다."""

from fastapi import APIRouter, HTTPException, status

from app.core.api_response import ApiResponse
from app.core.exceptions import ExternalServiceError
from app.schemas.chat_schema import ChatRequest
from app.services.chat_service import call_gemini

chat_router = APIRouter(prefix="/chat", tags=["Chat"])


@chat_router.post("/gemini", response_model=ApiResponse)
def chat_gemini(chat_request: ChatRequest) -> ApiResponse:
    try:
        return ApiResponse(message="Gemini 응답을 생성했습니다.", data=call_gemini(chat_request))
    except ExternalServiceError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error

