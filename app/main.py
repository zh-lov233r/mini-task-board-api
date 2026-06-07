from fastapi import FastAPI, HTTPException, status

from app.models import CommentCreate, TaskCreate, TaskStatusUpdate
from app.services.comment_service import add_comment, list_comments
from app.services.task_service import create_task, get_task, update_task_status

app = FastAPI(title="Mini Task Board API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task_endpoint(payload: TaskCreate) -> dict:
    try:
        return create_task(payload.title, payload.description, payload.priority)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/tasks/{task_id}")
def get_task_endpoint(task_id: str) -> dict:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task


@app.patch("/tasks/{task_id}/status")
def update_task_status_endpoint(
    task_id: str, payload: TaskStatusUpdate
) -> dict:
    task = update_task_status(task_id, payload.status)
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task


@app.post(
    "/tasks/{task_id}/comments",
    status_code=status.HTTP_201_CREATED,
)
def add_comment_endpoint(task_id: str, payload: CommentCreate) -> dict:
    try:
        comment = add_comment(task_id, payload.content)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    if comment is None:
        raise HTTPException(status_code=404, detail="task not found")
    return comment


@app.get("/tasks/{task_id}/comments")
def list_comments_endpoint(task_id: str) -> list[dict]:
    comments = list_comments(task_id)
    if comments is None:
        raise HTTPException(status_code=404, detail="task not found")
    return comments
