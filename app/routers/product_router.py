"""상품 CRUD HTTP 엔드포인트입니다."""

from fastapi import APIRouter, HTTPException, status

from app.core.api_response import ApiResponse
from app.core.exceptions import ExternalServiceError, ResourceNotFoundError
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.services.product_service import (
    product_create,
    product_delete,
    product_get,
    product_get_all,
    product_update,
)

product_router = APIRouter(prefix="/products", tags=["Products"])


def _raise_http_error(error: Exception) -> None:
    if isinstance(error, ResourceNotFoundError):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    if isinstance(error, ExternalServiceError):
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error)) from error
    raise error


@product_router.post("", response_model=ApiResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate) -> ApiResponse:
    try:
        return ApiResponse(message="상품이 등록되었습니다.", data=product_create(product))
    except (ResourceNotFoundError, ExternalServiceError) as error:
        _raise_http_error(error)


@product_router.get("/{product_id}", response_model=ApiResponse)
def get_product(product_id: str) -> ApiResponse:
    try:
        return ApiResponse(message="상품을 조회했습니다.", data=product_get(product_id))
    except (ResourceNotFoundError, ExternalServiceError) as error:
        _raise_http_error(error)


@product_router.get("", response_model=ApiResponse)
def get_products() -> ApiResponse:
    try:
        return ApiResponse(message="상품 목록을 조회했습니다.", data=product_get_all())
    except ExternalServiceError as error:
        _raise_http_error(error)


@product_router.put("/{product_id}", response_model=ApiResponse)
def update_product(product_id: str, product: ProductUpdate) -> ApiResponse:
    try:
        return ApiResponse(message="상품이 수정되었습니다.", data=product_update(product_id, product))
    except (ResourceNotFoundError, ExternalServiceError) as error:
        _raise_http_error(error)


@product_router.delete("/{product_id}", response_model=ApiResponse)
def delete_product(product_id: str) -> ApiResponse:
    try:
        return ApiResponse(message="상품이 삭제되었습니다.", data=product_delete(product_id))
    except (ResourceNotFoundError, ExternalServiceError) as error:
        _raise_http_error(error)

