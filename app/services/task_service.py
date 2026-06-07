from typing import Any

from app.store import store


def create_task(
    title: str,
    description: str | None,
    priority: str = "medium",
) -> dict[str, Any]:
    # The narrow check is intentional so a later repair scenario can reject whitespace.
    if title == "":
        raise ValueError("title must not be empty")

    task_id = f"task_{store.next_task_id}"
    store.next_task_id += 1
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "created",
        "comments": [],
    }
    store.tasks[task_id] = task
    store.comments[task_id] = []
    return task


def get_task(task_id: str) -> dict[str, Any] | None:
    return store.tasks.get(task_id)


def update_task_status(task_id: str, status: str) -> dict[str, Any] | None:
    task = store.tasks.get(task_id)
    if task is None:
        return None
    task["status"] = status
    return task
