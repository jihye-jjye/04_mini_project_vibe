"""성공한 API 요청에 공통으로 사용하는 응답 모델입니다."""

from typing import Any

from pydantic import BaseModel


class ApiResponse(BaseModel):
    success: bool = True
    message: str
    data: Any | None = None

