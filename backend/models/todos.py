"""Pydantic models for the FastAPI backend.

These are transport-layer schemas; domain validation is still enforced by
`todo_app.models.task.Task`.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str = Field(..., description="Todo title")
    description: str = Field("", description="Optional description")


class TodoUpdate(BaseModel):
    title: str | None = Field(None, description="New title")
    description: str | None = Field(None, description="New description")
    status: str | None = Field(None, description="'complete' or 'incomplete'")


class TodoOut(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime
