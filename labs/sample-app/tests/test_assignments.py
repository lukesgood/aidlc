"""Assignment 테스트 — '한 할 일에 담당자 1명' 규칙(교체 동작 포함)."""


def _make_user(client, name, email):
    return client.post("/users", json={"name": name, "email": email}).json()


def _make_task(client, creator_id):
    return client.post("/tasks", json={"title": "공유 작업", "created_by": creator_id}).json()


def test_assign_and_replace(client, user):
    second = _make_user(client, "이영희", "lee@example.com")
    task = _make_task(client, user["id"])

    # 최초 배정
    r1 = client.put(f"/tasks/{task['id']}/assignee", json={"user_id": user["id"]})
    assert r1.status_code == 200
    assert r1.json()["user_id"] == user["id"]

    # 규칙: 담당자는 1명 → 재배정 시 교체(새 행이 늘지 않음)
    r2 = client.put(f"/tasks/{task['id']}/assignee", json={"user_id": second["id"]})
    assert r2.status_code == 200
    assert r2.json()["user_id"] == second["id"]
    assert r2.json()["id"] == r1.json()["id"]  # 같은 assignment를 교체


def test_assign_unknown_user_404(client, user):
    task = _make_task(client, user["id"])
    resp = client.put(f"/tasks/{task['id']}/assignee", json={"user_id": 99999})
    assert resp.status_code == 404


def test_unassign(client, user):
    task = _make_task(client, user["id"])
    client.put(f"/tasks/{task['id']}/assignee", json={"user_id": user["id"]})
    resp = client.delete(f"/tasks/{task['id']}/assignee")
    assert resp.status_code == 204
    # 없는 담당자 해제는 404
    assert client.delete(f"/tasks/{task['id']}/assignee").status_code == 404
