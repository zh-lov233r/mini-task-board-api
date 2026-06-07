from typing import Literal, Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Literal["low", "medium", "high"] = "medium"


class TaskStatusUpdate(BaseModel):
    status: str


class CommentCreate(BaseModel):
    content: str
