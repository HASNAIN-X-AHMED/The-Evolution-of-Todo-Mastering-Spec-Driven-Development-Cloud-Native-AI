from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from ..db import get_session
from ..models.domain import Todo, User
from ..auth import get_current_user
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/api/todos", tags=["todos"])

class TodoCreate(BaseModel):
    title: str
    description: str = ""

class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None

class TodoOut(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime

@router.get("", response_model=List[TodoOut])
def get_todos(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    todos = session.exec(select(Todo).where(Todo.user_id == current_user.id)).all()
    return todos

@router.post("", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
def create_todo(
    payload: TodoCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_todo = Todo(
        title=payload.title,
        description=payload.description,
        status="incomplete",  # Set default status
        user_id=current_user.id
    )
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

@router.put("/{todo_id}", response_model=TodoOut)
def update_todo(
    todo_id: int,
    payload: TodoUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
    ).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    if payload.title is not None:
        db_todo.title = payload.title
    if payload.description is not None:
        db_todo.description = payload.description
    if payload.status is not None:
        db_todo.status = payload.status

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
    ).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    session.delete(db_todo)
    session.commit()
    return None