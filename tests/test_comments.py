import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.store import store

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store() -> None:
    store.reset()


def create_task() -> str:
    response = client.post("/tasks", json={"title": "Comment target"})
    return response.json()["id"]


def test_add_comment() -> None:
    task_id = create_task()

    response = client.post(
        f"/tasks/{task_id}/comments",
        json={"content": "Looks good"},
    )

    assert response.status_code == 201
    assert response.json()["content"] == "Looks good"


def test_list_comments() -> None:
    task_id = create_task()
    client.post(
        f"/tasks/{task_id}/comments",
        json={"content": "First"},
    )

    response = client.get(f"/tasks/{task_id}/comments")

    assert response.status_code == 200
    assert [comment["content"] for comment in response.json()] == ["First"]


def test_missing_task_returns_404() -> None:
    response = client.get("/tasks/task_404/comments")

    assert response.status_code == 404


def test_empty_comment_returns_422() -> None:
    task_id = create_task()

    response = client.post(
        f"/tasks/{task_id}/comments",
        json={"content": ""},
    )

    assert response.status_code == 422
