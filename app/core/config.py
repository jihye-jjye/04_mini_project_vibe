"""환경 변수 로딩과 필수 설정 검증을 담당합니다."""

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def get_required_env(name: str) -> str:
    """필수 환경 변수가 없거나 예시 값이면 이해하기 쉬운 오류를 발생시킵니다."""
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"필수 환경 변수 {name}이(가) 설정되지 않았습니다.")
    if value.startswith(("your-", "https://your-")):
        raise RuntimeError(f"환경 변수 {name}에 실제 값을 설정해 주세요.")
    return value


def get_optional_env(name: str, default: str) -> str:
    """선택 환경 변수는 설정되지 않았을 때 기본값을 반환합니다."""
    return os.getenv(name, default).strip() or default

