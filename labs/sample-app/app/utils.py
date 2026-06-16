"""공통 유틸 (시간 처리).

SQLite/PostgreSQL 간 타임존 처리 차이를 피하기 위해 내부적으로는 naive UTC로 통일한다.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional


def now_utc() -> datetime:
    """현재 시각을 naive UTC datetime으로 반환."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def to_naive_utc(dt: Optional[datetime]) -> Optional[datetime]:
    """tz-aware datetime이 들어오면 UTC로 변환 후 tzinfo를 제거한다.

    클라이언트가 ISO8601(+09:00 등)로 보내도 내부 비교가 깨지지 않도록 정규화한다.
    """
    if dt is None:
        return None
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    return dt
