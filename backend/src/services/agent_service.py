from typing import Dict, Any, Optional
from ..mcp.task_operations import TaskOperations
import uuid


class AgentService:
    def __init__(self, task_operations: TaskOperations):
        self.task_operations = task_operations

    def process_natural_language_request(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Process a natural language request and determine which MCP tool(s) to call
        """
        # Simple intent detection logic - in a real implementation, this would use
        # AI/ML models to understand the user's intent
        message_lower = message.lower().strip()

        # Detect intent based on keywords
        if any(word in message_lower for word in ["add", "create", "make", "new"]):
            return self._handle_add_task_intent(user_id, message)
        elif any(word in message_lower for word in ["list", "show", "view", "get", "all"]):
            return self._handle_list_tasks_intent(user_id, message)
        elif any(word in message_lower for word in ["complete", "done", "finish", "mark"]):
            return self._handle_complete_task_intent(user_id, message)
        elif any(word in message_lower for word in ["update", "change", "modify", "edit"]):
            return self._handle_update_task_intent(user_id, message)
        elif any(word in message_lower for word in ["delete", "remove", "cancel"]):
            return self._handle_delete_task_intent(user_id, message)
        else:
            # Default: return a general response
            return {
                "response": f"I understood your request: '{message}'. How would you like me to help with your tasks?",
                "task_operation_result": {
                    "operation": "none",
                    "task_id": None,
                    "success": True,
                    "message": "General request processed"
                }
            }

    def _extract_task_details(self, message: str) -> Dict[str, Any]:
        """
        Extract task details from a natural language message
        """
        # This is a simplified extraction - in reality, this would use NLP techniques
        details = {
            "title": "",
            "description": "",
            "due_date": None,
            "priority": None
        }

        # Extract title (basic approach)
        # Look for patterns like "add X" or "create X"
        if "add" in message.lower():
            parts = message.split("add", 1)
            if len(parts) > 1:
                details["title"] = parts[1].strip().split(" to my")[0].strip()
        elif "create" in message.lower():
            parts = message.split("create", 1)
            if len(parts) > 1:
                details["title"] = parts[1].strip().split(" for me")[0].strip()

        # Extract priority if mentioned
        if "high priority" in message_lower or "urgent" in message_lower:
            details["priority"] = "high"
        elif "low priority" in message_lower:
            details["priority"] = "low"
        elif "medium priority" in message_lower:
            details["priority"] = "medium"

        return details

    def _handle_add_task_intent(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Handle requests to add/create tasks
        """
        task_details = self._extract_task_details(message)

        result = self.task_operations.add_task(
            user_id=user_id,
            title=task_details["title"],
            description=task_details["description"],
            due_date=task_details["due_date"],
            priority=task_details["priority"]
        )

        if result["success"]:
            response = f"I've created the task: '{task_details['title']}'."
        else:
            response = f"I couldn't create the task: {result['message']}."

        return {
            "response": response,
            "task_operation_result": result
        }

    def _handle_list_tasks_intent(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Handle requests to list/view tasks
        """
        # Extract filters if any
        status_filter = None
        priority_filter = None

        if "pending" in message_lower:
            status_filter = "pending"
        elif "completed" in message_lower:
            status_filter = "completed"
        elif "in progress" in message_lower:
            status_filter = "in_progress"

        if "high priority" in message_lower:
            priority_filter = "high"
        elif "low priority" in message_lower:
            priority_filter = "low"

        result = self.task_operations.list_tasks(
            user_id=user_id,
            status=status_filter,
            priority=priority_filter
        )

        if result["success"]:
            task_count = len(result.get("tasks", []))
            if task_count == 0:
                response = "You don't have any tasks matching that criteria."
            else:
                response = f"You have {task_count} task(s). "
                if task_count <= 5:  # Show titles for small lists
                    task_titles = [task["title"] for task in result["tasks"]]
                    response += f"They are: {', '.join(task_titles)}."
                else:
                    response += f"I can list them individually if you'd like."
        else:
            response = f"I couldn't retrieve your tasks: {result['message']}."

        return {
            "response": response,
            "task_operation_result": result
        }

    def _handle_complete_task_intent(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Handle requests to complete tasks
        """
        # This would need more sophisticated task identification in a real implementation
        # For now, we'll just return a message indicating the intent
        response = "To complete a task, I need to know which specific task. Could you please specify the task name or ID?"

        return {
            "response": response,
            "task_operation_result": {
                "operation": "none",
                "task_id": None,
                "success": False,
                "message": "Task identification needed for completion"
            }
        }

    def _handle_update_task_intent(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Handle requests to update tasks
        """
        # This would need more sophisticated task identification in a real implementation
        response = "To update a task, I need to know which specific task and what changes to make. Could you please provide more details?"

        return {
            "response": response,
            "task_operation_result": {
                "operation": "none",
                "task_id": None,
                "success": False,
                "message": "Task identification and update details needed"
            }
        }

    def _handle_delete_task_intent(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Handle requests to delete tasks
        """
        # This would need more sophisticated task identification in a real implementation
        response = "To delete a task, I need to know which specific task. Could you please specify the task name or ID?"

        return {
            "response": response,
            "task_operation_result": {
                "operation": "none",
                "task_id": None,
                "success": False,
                "message": "Task identification needed for deletion"
            }
        }

    def chain_tools_if_needed(self, user_id: uuid.UUID, message: str) -> Dict[str, Any]:
        """
        Chain multiple tools if needed for complex requests
        """
        # For now, we just process with a single intent
        # In a more complex implementation, this would identify when multiple operations
        # are needed and coordinate them
        return self.process_natural_language_request(user_id, message)