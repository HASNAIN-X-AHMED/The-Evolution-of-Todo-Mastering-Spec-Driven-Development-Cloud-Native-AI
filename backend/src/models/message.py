from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import uuid
from enum import Enum


class SenderType(str, Enum):
    user = "user"
    assistant = "assistant"


class MessageType(str, Enum):
    text = "text"
    command = "command"
    confirmation = "confirmation"
    error = "error"


class MessageBase(SQLModel):
    conversation_id: uuid.UUID = Field(foreign_key="conversation.id")
    sender_type: SenderType
    content: str = Field(sa_column_kwargs={"nullable": False})
    message_type: MessageType = Field(default=MessageType.text)


class Message(MessageBase, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class MessageCreate(MessageBase):
    pass


class MessageRead(MessageBase):
    id: uuid.UUID
    timestamp: datetime