import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store() -> None:
    store.reset()


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task() -> None:
    response = client.post(
        "/tasks",
        json={"title": "Ship demo", "description": "Prepare the demo"},
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": "task_1",
        "title": "Ship demo",
        "description": "Prepare the demo",
        "status": "created",
        "comments": [],
    }


def test_create_task_preserves_valid_title_whitespace() -> None:
    response = client.post("/tasks", json={"title": "  Ship demo  "})

    assert response.status_code == 201
    assert response.json()["title"] == "  Ship demo  "


def test_get_task() -> None:
    created = client.post("/tasks", json={"title": "Read task"}).json()

    response = client.get(f"/tasks/{created['id']}")

    assert response.status_code == 200
    assert response.json()["title"] == "Read task"


def test_missing_task_returns_404() -> None:
    response = client.get("/tasks/task_404")

    assert response.status_code == 404


def test_empty_title_returns_422() -> None:
    response = client.post("/tasks", json={"title": ""})

    assert response.status_code == 422
