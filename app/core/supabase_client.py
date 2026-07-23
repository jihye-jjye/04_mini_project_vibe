"""Supabase PostgreSQL 클라이언트를 한 곳에서 생성합니다."""

from supabase import Client, create_client

from app.core.config import get_required_env


def get_supabase() -> Client:
    """환경 변수의 URL과 service role key로 Supabase 클라이언트를 반환합니다."""
    return create_client(
        get_required_env("SUPABASE_URL"),
        get_required_env("SUPABASE_SERVICE_ROLE_KEY"),
    )

