from typing import Any

from app.store import store


def add_comment(task_id: str, content: str) -> dict[str, Any] | None:
    if task_id not in store.tasks:
        return None
    if content == "":
        raise ValueError("content must not be empty")

    comment = {
        "id": f"comment_{store.next_comment_id}",
        "task_id": task_id,
        "content": content,
    }
    store.next_comment_id += 1
    store.comments[task_id].append(comment)
    store.tasks[task_id]["comments"].append(comment)
    return comment


def list_comments(task_id: str) -> list[dict[str, Any]] | None:
    if task_id not in store.tasks:
        return None
    return store.comments[task_id]
