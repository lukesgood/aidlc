"""환경 설정 (Configuration).

운영(Operations) 단계에서 SQLite → PostgreSQL 전환을 위해 DATABASE_URL을 환경변수로 분리한다.
"""
from __future__ import annotations

import os


class Settings:
    # 로컬 기본값은 SQLite. 운영에서는 DATABASE_URL=postgresql+psycopg://... 로 교체.
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./task_tracker.db")
    # 마감 임박 알림 기준 시간(시간 단위). 비즈니스 규칙: 마감 N시간 전 알림.
    due_soon_hours: int = int(os.getenv("DUE_SOON_HOURS", "24"))
    # 구조적 로그 on/off (Observability).
    json_logs: bool = os.getenv("JSON_LOGS", "1") == "1"


settings = Settings()
