"""확장 과제 #1 — 페이지네이션 테스트.

비즈니스 의도: 할 일이 많아져도 목록 응답을 limit/offset으로 잘라 받을 수 있어야 한다.
수용 기준(Acceptance Criteria):
  - limit/offset 미지정 시 기존 동작과 호환(리스트 반환).
  - limit=N 이면 최대 N건만 반환.
  - offset=K 이면 K건을 건너뛴다.
  - limit 범위(1~200), offset(>=0) 밖이면 422.
"""


def _seed_tasks(client, user_id, count):
    for i in range(count):
        client.post("/tasks", json={"title": f"작업-{i:02d}", "created_by": user_id})


def test_limit_caps_results(client, user):
    _seed_tasks(client, user["id"], 5)
    resp = client.get("/tasks", params={"limit": 2})
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_offset_skips_results(client, user):
    _seed_tasks(client, user["id"], 5)
    page1 = client.get("/tasks", params={"limit": 2, "offset": 0}).json()
    page2 = client.get("/tasks", params={"limit": 2, "offset": 2}).json()
    # 두 페이지는 겹치지 않는다.
    ids1 = {t["id"] for t in page1}
    ids2 = {t["id"] for t in page2}
    assert ids1.isdisjoint(ids2)
    assert len(page1) == 2 and len(page2) == 2


def test_default_is_backward_compatible(client, user):
    _seed_tasks(client, user["id"], 3)
    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert len(resp.json()) == 3  # 기존처럼 전체(기본 limit 이내) 반환


def test_invalid_pagination_rejected(client):
    assert client.get("/tasks", params={"limit": 0}).status_code == 422
    assert client.get("/tasks", params={"limit": 999}).status_code == 422
    assert client.get("/tasks", params={"offset": -1}).status_code == 422


def test_users_pagination(client):
    for i in range(4):
        client.post("/users", json={"name": f"U{i}", "email": f"u{i}@example.com"})
    resp = client.get("/users", params={"limit": 2, "offset": 2})
    assert resp.status_code == 200
    assert len(resp.json()) == 2
