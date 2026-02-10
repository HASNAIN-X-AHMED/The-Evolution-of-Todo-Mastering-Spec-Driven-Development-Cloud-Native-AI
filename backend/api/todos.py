import logging
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlmodel import Session, select
from database import get_session_dep
from models.domain import Todo, User
from auth import get_current_user
from pydantic import BaseModel
from typing import Optional

logger = logging.getLogger(__name__)

class TodoCreate(BaseModel):
    title: str
    description: str = ""
    status: str = "incomplete"

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

router = APIRouter(prefix="/api/todos", tags=["todos"])

@router.get("/", response_model=list[Todo])
async def get_todos(
    session: Session = Depends(get_session_dep),
    current_user: User = Depends(get_current_user)
):
    """Get all todos for the current user"""
    try:
        todos = session.exec(
            select(Todo).where(Todo.user_id == current_user.id)
        ).all()
        return todos
    except Exception as e:
        logger.error(f"Get todos error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error retrieving todos"}
        )

@router.post("/", response_model=Todo)
async def create_todo(
    todo: TodoCreate,
    session: Session = Depends(get_session_dep),
    current_user: User = Depends(get_current_user)
):
    """Create a new todo for the current user"""
    try:
        db_todo = Todo(
            title=todo.title,
            description=todo.description,
            status=todo.status,
            user_id=current_user.id
        )
        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo
    except Exception as e:
        logger.error(f"Create todo error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error creating todo"}
        )

@router.get("/{todo_id}", response_model=Todo)
async def get_todo(
    todo_id: int,
    session: Session = Depends(get_session_dep),
    current_user: User = Depends(get_current_user)
):
    """Get a specific todo by ID"""
    try:
        todo = session.exec(
            select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
        ).first()
        if not todo:
            return JSONResponse(
                status_code=404,
                content={"detail": "Todo not found"}
            )
        return todo
    except Exception as e:
        logger.error(f"Get todo error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error retrieving todo"}
        )

@router.put("/{todo_id}", response_model=Todo)
async def update_todo(
    todo_id: int,
    todo_update: TodoUpdate,
    session: Session = Depends(get_session_dep),
    current_user: User = Depends(get_current_user)
):
    """Update a specific todo by ID"""
    try:
        db_todo = session.exec(
            select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
        ).first()
        if not db_todo:
            return JSONResponse(
                status_code=404,
                content={"detail": "Todo not found"}
            )

        # Update only the fields that are provided
        update_data = todo_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_todo, key, value)

        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo
    except Exception as e:
        logger.error(f"Update todo error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error updating todo"}
        )

@router.delete("/{todo_id}")
async def delete_todo(
    todo_id: int,
    session: Session = Depends(get_session_dep),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific todo by ID"""
    try:
        todo = session.exec(
            select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
        ).first()
        if not todo:
            return JSONResponse(
                status_code=404,
                content={"detail": "Todo not found"}
            )

        session.delete(todo)
        session.commit()
        return {"detail": "Todo deleted successfully"}
    except Exception as e:
        logger.error(f"Delete todo error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error deleting todo"}
        )