from typing import Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskStatusUpdate(BaseModel):
    status: str


class CommentCreate(BaseModel):
    content: str
