from datetime import datetime

from pydantic import BaseModel


class CommentCreate(BaseModel):
    content: str


class CommentUser(BaseModel):
    id: int
    name: str
    lastname: str


class CommentOut(BaseModel):
    id: int
    content: str
    created_at: datetime
    user: CommentUser
