"""Todo service layer using SQLModel/PostgreSQL."""

from sqlmodel import Session, select
from typing import List, Optional
from backend.db import get_session
from backend.models.domain import Todo
from contextlib import contextmanager

def get_todos_by_user(session: Session, user_id: int) -> List[Todo]:
    """Get all todos for a specific user."""
    todos = session.exec(
        select(Todo).where(Todo.user_id == user_id)
    ).all()
    return todos

def create_todo(session: Session, user_id: int, title: str, description: str = "") -> Todo:
    """Create a new todo for a user."""
    todo = Todo(
        title=title,
        description=description,
        status="incomplete",
        user_id=user_id
    )
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

def get_todo_by_id(session: Session, todo_id: int, user_id: int) -> Optional[Todo]:
    """Get a specific todo by ID and user ID."""
    todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    ).first()
    return todo

def update_todo(session: Session, todo_id: int, user_id: int, title: Optional[str] = None,
                description: Optional[str] = None, status: Optional[str] = None) -> Optional[Todo]:
    """Update a todo if it belongs to the user."""
    todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    ).first()

    if not todo:
        return None

    if title is not None:
        todo.title = title
    if description is not None:
        todo.description = description
    if status is not None:
        todo.status = status

    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

def delete_todo(session: Session, todo_id: int, user_id: int) -> bool:
    """Delete a todo if it belongs to the user."""
    from sqlmodel import select  # Import here to avoid circular import issues

    todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    ).first()

    if not todo:
        return False

    session.delete(todo)
    session.commit()
    return True