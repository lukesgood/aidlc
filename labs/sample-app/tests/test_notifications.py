"""Notification 테스트 — 마감 임박 알림과 스캔 멱등성."""
from datetime import timedelta

from app.utils import now_utc


def _iso(dt):
    return dt.replace(microsecond=0).isoformat()


def _task(client, creator_id, title, due_at=None, status=None):
    payload = {"title": title, "created_by": creator_id}
    if due_at is not None:
        payload["due_at"] = _iso(due_at)
    created = client.post("/tasks", json=payload).json()
    if status:
        client.patch(f"/tasks/{created['id']}", json={"status": status})
    return created


def test_due_soon_creates_notification(client, user):
    _task(client, user["id"], "임박 작업", due_at=now_utc() + timedelta(hours=3))
    _task(client, user["id"], "여유 작업", due_at=now_utc() + timedelta(days=5))

    created = client.post("/notifications/scan", params={"within_hours": 24}).json()
    assert len(created) == 1
    assert "임박 작업" in created[0]["message"]


def test_scan_is_idempotent(client, user):
    _task(client, user["id"], "임박 작업", due_at=now_utc() + timedelta(hours=3))
    first = client.post("/notifications/scan", params={"within_hours": 24}).json()
    second = client.post("/notifications/scan", params={"within_hours": 24}).json()
    assert len(first) == 1
    assert len(second) == 0  # 멱등성: 두 번째 스캔은 새 알림을 만들지 않음

    listed = client.get("/notifications").json()
    assert len(listed) == 1


def test_done_task_not_notified(client, user):
    _task(
        client,
        user["id"],
        "완료된 임박 작업",
        due_at=now_utc() + timedelta(hours=3),
        status="done",
    )
    created = client.post("/notifications/scan", params={"within_hours": 24}).json()
    assert len(created) == 0


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}
