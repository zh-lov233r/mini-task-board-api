from typing import Literal, Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskStatusUpdate(BaseModel):
    status: Literal["pending", "running", "done"]


class CommentCreate(BaseModel):
    content: str
