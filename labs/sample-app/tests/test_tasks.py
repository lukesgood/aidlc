"""Task 관련 테스트 — CRUD와 '마감일 과거 불가' 규칙."""
from datetime import timedelta

from app.utils import now_utc


def _iso(dt):
    return dt.replace(microsecond=0).isoformat()


def test_create_task_minimal(client, user):
    resp = client.post("/tasks", json={"title": "문서 작성", "created_by": user["id"]})
    assert resp.status_code == 201
    body = resp.json()
    assert body["status"] == "todo"
    assert body["priority"] == "medium"


def test_create_task_with_future_due(client, user):
    future = now_utc() + timedelta(days=2)
    resp = client.post(
        "/tasks",
        json={"title": "배포 준비", "due_at": _iso(future), "created_by": user["id"]},
    )
    assert resp.status_code == 201


def test_due_date_in_past_rejected(client, user):
    past = now_utc() - timedelta(hours=1)
    resp = client.post(
        "/tasks",
        json={"title": "지각 작업", "due_at": _iso(past), "created_by": user["id"]},
    )
    assert resp.status_code == 400
    assert "과거" in resp.json()["detail"]


def test_create_task_unknown_user_404(client):
    resp = client.post("/tasks", json={"title": "유령", "created_by": 12345})
    assert resp.status_code == 404


def test_update_task_status(client, user):
    created = client.post("/tasks", json={"title": "리뷰", "created_by": user["id"]}).json()
    resp = client.patch(f"/tasks/{created['id']}", json={"status": "doing"})
    assert resp.status_code == 200
    assert resp.json()["status"] == "doing"


def test_list_tasks_filter_by_status(client, user):
    t1 = client.post("/tasks", json={"title": "A", "created_by": user["id"]}).json()
    client.post("/tasks", json={"title": "B", "created_by": user["id"]})
    client.patch(f"/tasks/{t1['id']}", json={"status": "done"})

    done = client.get("/tasks", params={"status": "done"}).json()
    assert len(done) == 1
    assert done[0]["title"] == "A"
