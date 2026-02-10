from fastapi import FastAPI, HTTPException, status
from sqlmodel import Session, create_engine
from contextlib import asynccontextmanager
from typing import Optional
import uuid
from datetime import datetime

from .models.user import User
from .models.task import Task, TaskCreate, TaskUpdate
from .models.conversation import Conversation, ConversationCreate
from .models.message import Message, MessageCreate
from .services.task_service import TaskService
from .services.conversation_service import ConversationService
from .services.agent_service import AgentService
from .mcp.task_operations import TaskOperations
from .mcp.validation import validate_user_exists
from .database import get_session, DATABASE_URL

# Create the FastAPI app
app = FastAPI(title="Todo AI Chatbot API", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo AI Chatbot API"}


@app.post("/api/{user_id}/chat", response_model=dict)
async def chat_endpoint(
    user_id: str,
    message: str,
    conversation_id: Optional[str] = None
):
    """
    Main chat endpoint that implements the complete end-to-end flow:
    1. Receive user message
    2. Authenticate user
    3. Load conversation history from database
    4. Store new user message
    5. Run OpenAI Agent with full context
    6. Agent invokes MCP tools if required
    7. MCP tools update database
    8. Store assistant response
    9. Return response, conversation_id, and tool_calls
    """
    try:
        user_uuid = uuid.UUID(user_id)

        # 2. Authenticate user
        with Session(engine) as session:
            # For the demo, we'll allow any user ID to proceed
            # In a real implementation, you'd require proper user authentication
            # if not validate_user_exists(session, user_uuid):
            #     raise HTTPException(
            #         status_code=status.HTTP_404_NOT_FOUND,
            #         detail="User not found"
            #     )

            # Initialize services

            # Initialize services
            task_service = TaskService(session)
            conversation_service = ConversationService(session)
            task_ops = TaskOperations(task_service)
            agent_service = AgentService(task_ops)

            # 3. Load conversation history from database (or create new)
            conv_id = None
            if conversation_id:
                conv_id = uuid.UUID(conversation_id)

                # Verify the conversation belongs to the user
                existing_conversation = conversation_service.get_conversation_by_id(conv_id, user_uuid)
                if not existing_conversation:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Conversation not found or not owned by user"
                    )
            else:
                # Create a new conversation
                conv_create = ConversationCreate(
                    title=f"Conversation with {message[:50]}...",
                    user_id=user_uuid
                )
                new_conv = conversation_service.create_conversation(conv_create)
                conv_id = new_conv.id

            # 4. Store new user message
            user_message = MessageCreate(
                conversation_id=conv_id,
                sender_type="user",
                content=message,
                message_type="text"
            )
            conversation_service.add_message_to_conversation(conv_id, user_message)

            # 5. Run OpenAI Agent with full context (message and conversation history)
            result = agent_service.process_natural_language_request(user_uuid, message)

            # 6 & 7. The agent service processes the request, which may invoke MCP tools
            # that update the database as needed

            # 8. Store assistant response
            assistant_message = MessageCreate(
                conversation_id=conv_id,
                sender_type="assistant",
                content=result["response"],
                message_type="text"
            )
            conversation_service.add_message_to_conversation(conv_id, assistant_message)

            # 9. Return response, conversation_id, and tool_calls
            return {
                "response": result["response"],
                "conversation_id": str(conv_id),
                "task_operation_result": result["task_operation_result"]
            }
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id or conversation_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.get("/api/{user_id}/tasks", response_model=dict)
async def get_user_tasks(
    user_id: str,
    status_filter: Optional[str] = None,
    priority_filter: Optional[str] = None
):
    """
    Get all tasks for a specific user
    """
    try:
        user_uuid = uuid.UUID(user_id)

        with get_session() as session:
            if not validate_user_exists(session, user_uuid):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            task_service = TaskService(session)
            tasks = task_service.get_tasks_by_user(
                user_uuid,
                status_filter,
                priority_filter
            )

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

            return {"tasks": task_list}
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.post("/api/{user_id}/tasks", response_model=dict)
async def create_task(
    user_id: str,
    task_data: TaskCreate
):
    """
    Create a new task for a specific user
    """
    try:
        user_uuid = uuid.UUID(user_id)

        with get_session() as session:
            if not validate_user_exists(session, user_uuid):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            # Set the user_id in the task data
            task_data.user_id = user_uuid

            task_service = TaskService(session)
            task = task_service.create_task(task_data)

            return {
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
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.get("/api/{user_id}/tasks/{task_id}", response_model=dict)
async def get_task(
    user_id: str,
    task_id: str
):
    """
    Get a specific task for a user
    """
    try:
        user_uuid = uuid.UUID(user_id)
        task_uuid = uuid.UUID(task_id)

        with get_session() as session:
            if not validate_user_exists(session, user_uuid):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            task_service = TaskService(session)
            task = task_service.get_task_by_id(task_uuid, user_uuid)

            if not task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or not owned by user"
                )

            return {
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
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id or task_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.put("/api/{user_id}/tasks/{task_id}", response_model=dict)
async def update_task(
    user_id: str,
    task_id: str,
    task_update: TaskUpdate
):
    """
    Update a specific task for a user
    """
    try:
        user_uuid = uuid.UUID(user_id)
        task_uuid = uuid.UUID(task_id)

        with get_session() as session:
            if not validate_user_exists(session, user_uuid):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            task_service = TaskService(session)
            updated_task = task_service.update_task(task_uuid, user_uuid, task_update)

            if not updated_task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or not owned by user"
                )

            return {
                "id": str(updated_task.id),
                "title": updated_task.title,
                "description": updated_task.description,
                "due_date": updated_task.due_date.isoformat() if updated_task.due_date else None,
                "priority": updated_task.priority.value,
                "status": updated_task.status.value,
                "created_at": updated_task.created_at.isoformat(),
                "updated_at": updated_task.updated_at.isoformat(),
                "completed_at": updated_task.completed_at.isoformat() if updated_task.completed_at else None
            }
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id or task_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.delete("/api/{user_id}/tasks/{task_id}")
async def delete_task(
    user_id: str,
    task_id: str
):
    """
    Delete a specific task for a user
    """
    try:
        user_uuid = uuid.UUID(user_id)
        task_uuid = uuid.UUID(task_id)

        with get_session() as session:
            if not validate_user_exists(session, user_uuid):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            task_service = TaskService(session)
            success = task_service.delete_task(task_uuid, user_uuid)

            if not success:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or not owned by user"
                )

            return {"message": "Task deleted successfully"}
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user_id or task_id format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


# Create database engine
# In a real implementation, you would configure this with environment variables
from .database import DATABASE_URL
engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)