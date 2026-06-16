"""데이터베이스 연결 (SQLAlchemy).

Context & Memory 관점: 영속 상태를 코드와 분리해 한 곳에서 관리한다.
"""
from __future__ import annotations

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from .config import settings

# SQLite는 단일 스레드 기본값이라 FastAPI의 멀티스레드 테스트를 위해 옵션을 추가한다.
connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}

engine = create_engine(settings.database_url, connect_args=connect_args, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)
Base = declarative_base()


def get_db():
    """FastAPI 의존성: 요청마다 세션을 열고 닫는다."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """테이블 생성. 실습 단순화를 위해 마이그레이션 대신 create_all 사용."""
    # models를 import 해야 Base.metadata에 테이블이 등록된다.
    from . import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
