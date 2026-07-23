"""Gemini 채팅 API가 사용하는 요청·응답 데이터 모델입니다."""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1, examples=["user-1"])
    prompt: str = Field(min_length=1, examples=["FastAPI가 무엇인가요?"])


class ChatResponse(BaseModel):
    answer: str = Field(min_length=1)

