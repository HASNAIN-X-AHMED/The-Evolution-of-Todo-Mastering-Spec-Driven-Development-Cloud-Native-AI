from sqlmodel import Session, select
from typing import List, Optional
from ..models.task import Task, TaskCreate, TaskUpdate, TaskStatus
import uuid
from datetime import datetime


class TaskService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_task(self, task_create: TaskCreate) -> Task:
        """Create a new task"""
        task = Task.from_orm(task_create)
        self.db_session.add(task)
        self.db_session.commit()
        self.db_session.refresh(task)
        return task

    def get_task_by_id(self, task_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Task]:
        """Get a task by its ID for a specific user"""
        statement = select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
        return self.db_session.exec(statement).first()

    def get_tasks_by_user(
        self,
        user_id: uuid.UUID,
        status: Optional[TaskStatus] = None,
        priority: Optional[str] = None
    ) -> List[Task]:
        """Get all tasks for a user with optional filters"""
        statement = select(Task).where(Task.user_id == user_id)

        if status:
            statement = statement.where(Task.status == status)

        if priority:
            statement = statement.where(Task.priority == priority)

        return self.db_session.exec(statement).all()

    def update_task(self, task_id: uuid.UUID, user_id: uuid.UUID, task_update: TaskUpdate) -> Optional[Task]:
        """Update a task for a specific user"""
        task = self.get_task_by_id(task_id, user_id)
        if not task:
            return None

        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)

        if "status" in update_data and update_data["status"] == TaskStatus.completed:
            task.completed_at = datetime.utcnow()
        elif "status" in update_data and update_data["status"] != TaskStatus.completed:
            task.completed_at = None

        self.db_session.add(task)
        self.db_session.commit()
        self.db_session.refresh(task)
        return task

    def delete_task(self, task_id: uuid.UUID, user_id: uuid.UUID) -> bool:
        """Delete a task for a specific user"""
        task = self.get_task_by_id(task_id, user_id)
        if not task:
            return False

        self.db_session.delete(task)
        self.db_session.commit()
        return True

    def complete_task(self, task_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Task]:
        """Mark a task as completed"""
        task = self.get_task_by_id(task_id, user_id)
        if not task:
            return None

        task.status = TaskStatus.completed
        task.completed_at = datetime.utcnow()

        self.db_session.add(task)
        self.db_session.commit()
        self.db_session.refresh(task)
        return task