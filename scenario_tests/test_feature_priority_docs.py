from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


def test_priority_defaults_to_medium() -> None:
    store.reset()

    response = client.post("/tasks", json={"title": "Default priority"})

    assert response.status_code == 201
    assert response.json()["priority"] == "medium"


def test_high_priority_is_allowed() -> None:
    store.reset()

    response = client.post(
        "/tasks",
        json={"title": "Urgent work", "priority": "high"},
    )

    assert response.status_code == 201
    assert response.json()["priority"] == "high"


def test_unknown_priority_returns_422() -> None:
    store.reset()

    response = client.post(
        "/tasks",
        json={"title": "Invalid priority", "priority": "urgent"},
    )

    assert response.status_code == 422


def test_api_docs_describe_priority() -> None:
    content = Path("docs/api.md").read_text(encoding="utf-8").lower()

    for term in ("priority", "low", "medium", "high"):
        assert term in content
