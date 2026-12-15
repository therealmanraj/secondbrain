"""These tests run against the database in DATABASE_URL and clean up after themselves."""


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_create_get_delete_note(client):
    created = client.post("/notes", json={"title": "Test note", "content": "hello"})
    assert created.status_code == 201
    note = created.json()
    assert note["title"] == "Test note"

    fetched = client.get(f"/notes/{note['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["content"] == "hello"

    assert client.delete(f"/notes/{note['id']}").status_code == 204
    assert client.get(f"/notes/{note['id']}").status_code == 404


def test_create_note_requires_title(client):
    assert client.post("/notes", json={"title": ""}).status_code == 422
