from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


def test_new_task_defaults_to_pending() -> None:
    store.reset()

    response = client.post("/tasks", json={"title": "Pending task"})

    assert response.status_code == 201
    assert response.json()["status"] == "pending"
