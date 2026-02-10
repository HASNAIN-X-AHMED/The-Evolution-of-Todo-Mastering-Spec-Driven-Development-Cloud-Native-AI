from sqlmodel import Session, select
from typing import List, Optional
from ..models.conversation import Conversation, ConversationCreate
from ..models.message import Message, MessageCreate
import uuid
from datetime import datetime


class ConversationService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_conversation(self, conversation_create: ConversationCreate) -> Conversation:
        """Create a new conversation"""
        conversation = Conversation.from_orm(conversation_create)
        self.db_session.add(conversation)
        self.db_session.commit()
        self.db_session.refresh(conversation)
        return conversation

    def get_conversation_by_id(self, conversation_id: uuid.UUID, user_id: int) -> Optional[Conversation]:
        """Get a conversation by its ID for a specific user"""
        statement = select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        )
        return self.db_session.exec(statement).first()

    def add_message_to_conversation(
        self,
        conversation_id: uuid.UUID,
        message_create: MessageCreate
    ) -> Message:
        """Add a message to a conversation"""
        message = Message.from_orm(message_create)
        message.conversation_id = conversation_id
        self.db_session.add(message)
        self.db_session.commit()
        self.db_session.refresh(message)
        return message

    def get_messages_for_conversation(
        self,
        conversation_id: uuid.UUID,
        user_id: int,
        limit: int = 50
    ) -> List[Message]:
        """Get messages for a conversation (with user access validation)"""
        # First validate that the conversation belongs to the user
        conversation = self.get_conversation_by_id(conversation_id, user_id)
        if not conversation:
            return []

        statement = select(Message).where(
            Message.conversation_id == conversation_id
        ).order_by(Message.timestamp.desc()).limit(limit)

        return self.db_session.exec(statement).all()

    def update_conversation_title(self, conversation_id: uuid.UUID, user_id: uuid.UUID, title: str) -> Optional[Conversation]:
        """Update a conversation's title"""
        conversation = self.get_conversation_by_id(conversation_id, user_id)
        if not conversation:
            return None

        conversation.title = title
        conversation.updated_at = datetime.utcnow()

        self.db_session.add(conversation)
        self.db_session.commit()
        self.db_session.refresh(conversation)
        return conversation

    def close_conversation(self, conversation_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Conversation]:
        """Close a conversation by setting it as inactive"""
        conversation = self.get_conversation_by_id(conversation_id, user_id)
        if not conversation:
            return None

        conversation.is_active = False
        conversation.updated_at = datetime.utcnow()

        self.db_session.add(conversation)
        self.db_session.commit()
        self.db_session.refresh(conversation)
        return conversation