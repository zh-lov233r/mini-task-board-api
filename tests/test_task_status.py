import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store() -> None:
    store.reset()


def create_task() -> str:
    response = client.post("/tasks", json={"title": "Status task"})
    return response.json()["id"]


@pytest.mark.parametrize("task_status", ["pending", "running", "done"])
def test_allowed_status_updates(task_status: str) -> None:
    task_id = create_task()

    response = client.patch(
        f"/tasks/{task_id}/status",
        json={"status": task_status},
    )

    assert response.status_code == 200
    assert response.json()["status"] == task_status


def test_unknown_status_returns_422_without_updating_task() -> None:
    task_id = create_task()

    response = client.patch(
        f"/tasks/{task_id}/status",
        json={"status": "unknown"},
    )

    assert response.status_code == 422
    assert client.get(f"/tasks/{task_id}").json()["status"] == "created"
