from typing import Optional
from sqlmodel import SQLModel, Field

class TodoBase(SQLModel):
    title: str
    description: str = ""
    status: str = "incomplete"

class Todo(TodoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")