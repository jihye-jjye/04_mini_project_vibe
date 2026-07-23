from datetime import datetime

from fastapi.testclient import TestClient

from app.main import app
from app.routers import product_router
from app.schemas.product_schema import ProductPublic

client = TestClient(app)


def make_product(product_id: str = "product-1") -> ProductPublic:
    return ProductPublic(
        id=product_id,
        name="청바지",
        price=45000,
        created_at=datetime.fromisoformat("2026-07-22T10:30:00+09:00"),
    )


def test_create_product_returns_201(monkeypatch):
    monkeypatch.setattr(product_router, "product_create", lambda product: make_product())
    response = client.post("/products", json={"name": "청바지", "price": 45000})
    assert response.status_code == 201
    assert response.json()["data"]["id"] == "product-1"


def test_get_product_returns_404_when_missing(monkeypatch):
    from app.core.exceptions import ResourceNotFoundError

    def missing_product(_: str):
        raise ResourceNotFoundError("상품을 찾을 수 없습니다.")

    monkeypatch.setattr(product_router, "product_get", missing_product)
    response = client.get("/products/missing")
    assert response.status_code == 404


def test_create_product_rejects_invalid_price():
    response = client.post("/products", json={"name": "청바지", "price": 0})
    assert response.status_code == 422

