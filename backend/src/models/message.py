from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
import uuid
from datetime import datetime
from enum import Enum


class RoleEnum(str, Enum):
    user = "user"
    assistant = "assistant"


class MessageBase(SQLModel):
    role: RoleEnum
    content: str
    conversation_id: uuid.UUID = Field(foreign_key="conversations.id")
    metadata_json: Optional[dict] = Field(default=None, alias="metadata")


class Message(MessageBase, table=True):
    __tablename__ = "messages"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    conversation_id: uuid.UUID = Field(foreign_key="conversations.id")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to conversation
    conversation: "Conversation" = Relationship(back_populates="messages")


class MessageRead(MessageBase):
    id: uuid.UUID
    timestamp: datetime


class MessageCreate(MessageBase):
    pass


class MessageUpdate(SQLModel):
    content: Optional[str] = None
    metadata_json: Optional[dict] = Field(default=None, alias="metadata")