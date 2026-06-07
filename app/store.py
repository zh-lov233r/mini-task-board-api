from typing import Any


class InMemoryStore:
    def __init__(self) -> None:
        self.tasks: dict[str, dict[str, Any]] = {}
        self.comments: dict[str, list[dict[str, Any]]] = {}
        self.next_task_id = 1
        self.next_comment_id = 1

    def reset(self) -> None:
        self.tasks.clear()
        self.comments.clear()
        self.next_task_id = 1
        self.next_comment_id = 1


store = InMemoryStore()
