from sqlmodel import Session, select
from typing import List, Optional
from uuid import UUID
from ..models.conversation import Conversation, ConversationCreate, ConversationUpdate
from ..models.message import Message, MessageCreate, MessageUpdate, RoleEnum
from ..models.user import User


class ConversationService:
    def __init__(self, session: Session):
        self.session = session

    def create_conversation(self, conversation_data: ConversationCreate) -> Conversation:
        """Create a new conversation."""
        conversation = Conversation.model_validate(conversation_data)
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    def get_conversation_by_id(self, conversation_id: UUID) -> Optional[Conversation]:
        """Get a conversation by its ID."""
        return self.session.get(Conversation, conversation_id)

    def get_user_conversations(self, user_id: UUID) -> List[Conversation]:
        """Get all conversations for a specific user."""
        statement = select(Conversation).where(Conversation.user_id == user_id)
        return self.session.exec(statement).all()

    def update_conversation(self, conversation_id: UUID, conversation_data: ConversationUpdate) -> Optional[Conversation]:
        """Update a conversation."""
        conversation = self.session.get(Conversation, conversation_id)
        if conversation:
            for key, value in conversation_data.model_dump(exclude_unset=True).items():
                setattr(conversation, key, value)
            self.session.add(conversation)
            self.session.commit()
            self.session.refresh(conversation)
        return conversation

    def delete_conversation(self, conversation_id: UUID) -> bool:
        """Delete a conversation."""
        conversation = self.session.get(Conversation, conversation_id)
        if conversation:
            self.session.delete(conversation)
            self.session.commit()
            return True
        return False

    def add_message_to_conversation(
        self, 
        conversation_id: UUID, 
        content: str, 
        role: RoleEnum,
        metadata: Optional[dict] = None
    ) -> Message:
        """Add a message to a conversation."""
        message = Message(
            content=content,
            role=role,
            conversation_id=conversation_id,
            metadata_json=metadata
        )
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    def get_messages_for_conversation(self, conversation_id: UUID) -> List[Message]:
        """Get all messages for a specific conversation."""
        statement = select(Message).where(Message.conversation_id == conversation_id).order_by(Message.timestamp)
        return self.session.exec(statement).all()

    def get_recent_messages_for_user(self, user_id: UUID, limit: int = 10) -> List[Message]:
        """Get recent messages across all conversations for a specific user."""
        statement = (
            select(Message)
            .join(Conversation)
            .where(Conversation.user_id == user_id)
            .order_by(Message.timestamp.desc())
            .limit(limit)
        )
        return self.session.exec(statement).all()

    def get_latest_conversation_for_user(self, user_id: UUID) -> Optional[Conversation]:
        """Get the most recent conversation for a user."""
        statement = (
            select(Conversation)
            .where(Conversation.user_id == user_id)
            .order_by(Conversation.updated_at.desc())
            .limit(1)
        )
        return self.session.exec(statement).first()

    def update_message(self, message_id: UUID, message_data: MessageUpdate) -> Optional[Message]:
        """Update a message."""
        message = self.session.get(Message, message_id)
        if message:
            for key, value in message_data.model_dump(exclude_unset=True).items():
                setattr(message, key, value)
            self.session.add(message)
            self.session.commit()
            self.session.refresh(message)
        return message

    def delete_message(self, message_id: UUID) -> bool:
        """Delete a message."""
        message = self.session.get(Message, message_id)
        if message:
            self.session.delete(message)
            self.session.commit()
            return True
        return False