from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


def test_blank_title_returns_422() -> None:
    store.reset()

    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 422
