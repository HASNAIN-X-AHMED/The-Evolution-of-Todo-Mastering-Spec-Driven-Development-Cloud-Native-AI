from typing import Dict, Any, List, Optional
from ..models.task import TaskCreate, TaskUpdate, TaskStatus
from ..services.task_service import TaskService
from ..models.task import Task
import uuid


class TaskOperations:
    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def add_task(self, user_id: uuid.UUID, title: str, description: Optional[str] = None,
                 due_date: Optional[str] = None, priority: Optional[str] = None) -> Dict[str, Any]:
        """
        MCP tool to add a new task
        """
        try:
            # Prepare the task creation data
            task_data = {
                "title": title,
                "description": description,
                "user_id": user_id
            }

            if due_date:
                from datetime import datetime
                task_data["due_date"] = datetime.fromisoformat(due_date.replace('Z', '+00:00'))

            if priority:
                task_data["priority"] = priority

            task_create = TaskCreate(**task_data)
            task = self.task_service.create_task(task_create)

            return {
                "success": True,
                "operation": "create",
                "task_id": str(task.id),
                "message": f"Task '{task.title}' created successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "operation": "create",
                "task_id": None,
                "message": f"Failed to create task: {str(e)}"
            }

    def list_tasks(self, user_id: uuid.UUID, status: Optional[str] = None,
                   priority: Optional[str] = None) -> Dict[str, Any]:
        """
        MCP tool to list tasks for a user with optional filters
        """
        try:
            tasks = self.task_service.get_tasks_by_user(user_id, status, priority)

            task_list = []
            for task in tasks:
                task_dict = {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "due_date": task.due_date.isoformat() if task.due_date else None,
                    "priority": task.priority.value,
                    "status": task.status.value,
                    "created_at": task.created_at.isoformat(),
                    "updated_at": task.updated_at.isoformat(),
                    "completed_at": task.completed_at.isoformat() if task.completed_at else None
                }
                task_list.append(task_dict)

            return {
                "success": True,
                "operation": "list",
                "tasks": task_list,
                "message": f"Retrieved {len(task_list)} tasks"
            }
        except Exception as e:
            return {
                "success": False,
                "operation": "list",
                "tasks": [],
                "message": f"Failed to list tasks: {str(e)}"
            }

    def complete_task(self, user_id: uuid.UUID, task_id: str) -> Dict[str, Any]:
        """
        MCP tool to mark a task as completed
        """
        try:
            task_uuid = uuid.UUID(task_id)
            task = self.task_service.complete_task(task_uuid, user_id)

            if task:
                return {
                    "success": True,
                    "operation": "complete",
                    "task_id": str(task.id),
                    "message": f"Task '{task.title}' marked as completed"
                }
            else:
                return {
                    "success": False,
                    "operation": "complete",
                    "task_id": task_id,
                    "message": "Task not found or user not authorized"
                }
        except Exception as e:
            return {
                "success": False,
                "operation": "complete",
                "task_id": task_id,
                "message": f"Failed to complete task: {str(e)}"
            }

    def update_task(self, user_id: uuid.UUID, task_id: str, **kwargs) -> Dict[str, Any]:
        """
        MCP tool to update a task
        """
        try:
            task_uuid = uuid.UUID(task_id)

            # Prepare update data
            update_data = {}
            allowed_fields = {"title", "description", "due_date", "priority", "status"}

            for key, value in kwargs.items():
                if key in allowed_fields and value is not None:
                    if key == "due_date" and isinstance(value, str):
                        from datetime import datetime
                        update_data[key] = datetime.fromisoformat(value.replace('Z', '+00:00'))
                    else:
                        update_data[key] = value

            task_update = TaskUpdate(**update_data)
            updated_task = self.task_service.update_task(task_uuid, user_id, task_update)

            if updated_task:
                return {
                    "success": True,
                    "operation": "update",
                    "task_id": str(updated_task.id),
                    "message": f"Task '{updated_task.title}' updated successfully"
                }
            else:
                return {
                    "success": False,
                    "operation": "update",
                    "task_id": task_id,
                    "message": "Task not found or user not authorized"
                }
        except Exception as e:
            return {
                "success": False,
                "operation": "update",
                "task_id": task_id,
                "message": f"Failed to update task: {str(e)}"
            }

    def delete_task(self, user_id: uuid.UUID, task_id: str) -> Dict[str, Any]:
        """
        MCP tool to delete a task
        """
        try:
            task_uuid = uuid.UUID(task_id)
            success = self.task_service.delete_task(task_uuid, user_id)

            if success:
                return {
                    "success": True,
                    "operation": "delete",
                    "task_id": task_id,
                    "message": "Task deleted successfully"
                }
            else:
                return {
                    "success": False,
                    "operation": "delete",
                    "task_id": task_id,
                    "message": "Task not found or user not authorized"
                }
        except Exception as e:
            return {
                "success": False,
                "operation": "delete",
                "task_id": task_id,
                "message": f"Failed to delete task: {str(e)}"
            }