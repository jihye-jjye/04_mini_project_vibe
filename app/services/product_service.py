"""Supabase products 테이블의 CRUD 업무 로직입니다."""

from datetime import datetime
from zoneinfo import ZoneInfo

from app.core.exceptions import ExternalServiceError, ResourceNotFoundError
from app.core.supabase_client import get_supabase
from app.schemas.product_schema import ProductCreate, ProductPublic, ProductUpdate


def _to_product(data: dict) -> ProductPublic:
    """DB에서 반환한 딕셔너리를 검증된 API 응답 모델로 변환합니다."""
    return ProductPublic.model_validate(data)


def product_create(product: ProductCreate) -> ProductPublic:
    now = datetime.now(ZoneInfo("Asia/Seoul"))
    try:
        result = (
            get_supabase()
            .table("products")
            .insert(
                {
                    "id": now.strftime("%Y%m%d%H%M%S%f"),
                    "name": product.name,
                    "price": product.price,
                    "created_at": now.isoformat(),
                }
            )
            .execute()
        )
    except Exception as error:
        raise ExternalServiceError("상품을 저장하지 못했습니다.") from error
    if not result.data:
        raise ExternalServiceError("상품 저장 결과를 받지 못했습니다.")
    return _to_product(result.data[0])


def product_get(product_id: str) -> ProductPublic:
    try:
        result = get_supabase().table("products").select("*").eq("id", product_id).execute()
    except Exception as error:
        raise ExternalServiceError("상품 정보를 조회하지 못했습니다.") from error
    if not result.data:
        raise ResourceNotFoundError("상품을 찾을 수 없습니다.")
    return _to_product(result.data[0])


def product_get_all() -> list[ProductPublic]:
    try:
        result = get_supabase().table("products").select("*").order("created_at", desc=True).execute()
    except Exception as error:
        raise ExternalServiceError("상품 목록을 조회하지 못했습니다.") from error
    return [_to_product(item) for item in result.data or []]


def product_update(product_id: str, product: ProductUpdate) -> ProductPublic:
    try:
        result = (
            get_supabase()
            .table("products")
            .update({"name": product.name, "price": product.price})
            .eq("id", product_id)
            .execute()
        )
    except Exception as error:
        raise ExternalServiceError("상품을 수정하지 못했습니다.") from error
    if not result.data:
        raise ResourceNotFoundError("상품을 찾을 수 없습니다.")
    return _to_product(result.data[0])


def product_delete(product_id: str) -> ProductPublic:
    try:
        result = get_supabase().table("products").delete().eq("id", product_id).execute()
    except Exception as error:
        raise ExternalServiceError("상품을 삭제하지 못했습니다.") from error
    if not result.data:
        raise ResourceNotFoundError("상품을 찾을 수 없습니다.")
    return _to_product(result.data[0])

