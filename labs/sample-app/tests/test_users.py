"""User 관련 테스트."""


def test_create_and_get_user(client):
    resp = client.post("/users", json={"name": "김철수", "email": "kim@example.com"})
    assert resp.status_code == 201
    body = resp.json()
    assert body["id"] > 0
    assert body["email"] == "kim@example.com"

    got = client.get(f"/users/{body['id']}")
    assert got.status_code == 200
    assert got.json()["name"] == "김철수"


def test_duplicate_email_rejected(client):
    client.post("/users", json={"name": "A", "email": "dup@example.com"})
    resp = client.post("/users", json={"name": "B", "email": "dup@example.com"})
    assert resp.status_code == 409


def test_get_missing_user_404(client):
    assert client.get("/users/9999").status_code == 404


def test_invalid_email_rejected(client):
    resp = client.post("/users", json={"name": "X", "email": "not-an-email"})
    assert resp.status_code == 422  # pydantic 스키마 검증
