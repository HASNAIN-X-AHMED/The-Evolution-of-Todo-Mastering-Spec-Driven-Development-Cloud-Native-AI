from sqlmodel import Session, select
from ..models.user import User
from ..models.task import Task
from ..models.conversation import Conversation
import uuid


def validate_user_ownership_of_task(db_session: Session, user_id: uuid.UUID, task_id: uuid.UUID) -> bool:
    """
    Validate that a user owns a specific task
    """
    try:
        statement = select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
        task = db_session.exec(statement).first()
        return task is not None
    except Exception:
        return False


def validate_user_ownership_of_conversation(db_session: Session, user_id: uuid.UUID, conversation_id: uuid.UUID) -> bool:
    """
    Validate that a user owns a specific conversation
    """
    try:
        statement = select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        )
        conversation = db_session.exec(statement).first()
        return conversation is not None
    except Exception:
        return False


def validate_user_exists(db_session: Session, user_id: uuid.UUID) -> bool:
    """
    Validate that a user exists in the database
    """
    try:
        statement = select(User).where(User.id == user_id)
        user = db_session.exec(statement).first()
        return user is not None
    except Exception:
        return False


def validate_task_exists(db_session: Session, task_id: uuid.UUID) -> bool:
    """
    Validate that a task exists in the database (without checking ownership)
    """
    try:
        statement = select(Task).where(Task.id == task_id)
        task = db_session.exec(statement).first()
        return task is not None
    except Exception:
        return False


def validate_conversation_exists(db_session: Session, conversation_id: uuid.UUID) -> bool:
    """
    Validate that a conversation exists in the database (without checking ownership)
    """
    try:
        statement = select(Conversation).where(Conversation.id == conversation_id)
        conversation = db_session.exec(statement).first()
        return conversation is not None
    except Exception:
        return False