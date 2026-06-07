from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


def create_task() -> str:
    store.reset()
    response = client.post("/tasks", json={"title": "Status task"})
    return response.json()["id"]


def test_unknown_status_returns_422() -> None:
    task_id = create_task()

    response = client.patch(
        f"/tasks/{task_id}/status",
        json={"status": "unknown"},
    )

    assert response.status_code == 422


def test_running_status_is_allowed() -> None:
    task_id = create_task()

    response = client.patch(
        f"/tasks/{task_id}/status",
        json={"status": "running"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "running"
