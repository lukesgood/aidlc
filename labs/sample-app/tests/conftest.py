"""테스트 픽스처.

각 테스트는 격리된 인메모리 SQLite를 쓰고, get_db 의존성을 오버라이드한다.
이렇게 하면 실제 DB 없이도 빠르고 결정적(deterministic)으로 검증할 수 있다.
"""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def db_session():
    # StaticPool + 단일 인메모리 DB: 같은 연결을 공유해 테이블 상태가 유지된다.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        future=True,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client(db_session):
    def _override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = _override_get_db
    # startup 이벤트(init_db)는 테스트 DB와 무관하므로 우회하기 위해 컨텍스트 매니저 대신 직접 생성.
    test_client = TestClient(app)
    yield test_client
    app.dependency_overrides.clear()


@pytest.fixture()
def user(client):
    resp = client.post("/users", json={"name": "홍길동", "email": "hong@example.com"})
    assert resp.status_code == 201
    return resp.json()
