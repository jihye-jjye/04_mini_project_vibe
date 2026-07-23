"""FastAPI 애플리케이션 시작점입니다."""

from fastapi import FastAPI

from app.routers.chat_router import chat_router
from app.routers.product_router import product_router

app = FastAPI(title="Mini Project Vibe API", version="1.0.0")
app.include_router(product_router)
app.include_router(chat_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Render가 서비스 상태를 확인할 수 있는 공개 엔드포인트입니다."""
    return {"status": "ok"}

