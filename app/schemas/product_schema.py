"""상품 API가 사용하는 요청·응답 데이터 모델입니다."""

from datetime import datetime

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50, examples=["청바지"])
    price: int = Field(ge=1, examples=[45000])


class ProductUpdate(ProductCreate):
    """현재 프로젝트는 이름과 가격을 함께 받는 전체 수정을 사용합니다."""


class ProductPublic(BaseModel):
    id: str
    name: str
    price: int
    created_at: datetime

