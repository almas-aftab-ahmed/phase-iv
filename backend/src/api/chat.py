from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from uuid import UUID
import json
from ..models.message import MessageCreate, RoleEnum
from ..services.conversation_service import ConversationService
from ..database.database import get_session
from ..api.auth import get_current_user
from ..models.user import User
from ..agents.todo_agent import todo_agent


router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    message_id: str


@router.post("/", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    session=Depends(get_session)
):
    """
    Initiates or continues a conversation with the Todo AI agent.
    
    - **message**: The user's message to the AI agent
    - **conversation_id**: Existing conversation ID to continue; if omitted, a new conversation is started
    """
    conversation_service = ConversationService(session)
    
    try:
        # Get or create conversation
        if request.conversation_id:
            # Validate that the conversation belongs to the current user
            conversation = conversation_service.get_conversation_by_id(UUID(request.conversation_id))
            if not conversation or str(conversation.user_id) != current_user.id:
                raise HTTPException(status_code=403, detail="Access denied to this conversation")
        else:
            # Create a new conversation
            from ..models.conversation import ConversationCreate
            conversation_create = ConversationCreate(
                user_id=current_user.id,
                title=request.message[:50] + "..." if len(request.message) > 50 else request.message  # Auto-generate title
            )
            conversation = conversation_service.create_conversation(conversation_create)
        
        # Add user's message to the conversation
        user_message = MessageCreate(
            role=RoleEnum.user,
            content=request.message,
            conversation_id=conversation.id
        )
        user_msg_db = conversation_service.add_message_to_conversation(
            conversation_id=conversation.id,
            content=user_message.content,
            role=user_message.role,
            metadata=user_message.metadata_json
        )
        
        # Get conversation history for context
        messages = conversation_service.get_messages_for_conversation(conversation.id)
        conversation_history = [
            {
                "role": str(msg.role),
                "content": msg.content
            }
            for msg in messages[:-1]  # Exclude the current message
        ]
        
        # Process the message with the AI agent
        ai_response = todo_agent.process_message(
            user_message=request.message,
            user_id=current_user.id,
            conversation_history=conversation_history
        )
        
        # Add AI's response to the conversation
        ai_msg_db = conversation_service.add_message_to_conversation(
            conversation_id=conversation.id,
            content=ai_response,
            role=RoleEnum.assistant
        )
        
        # Update conversation's updated_at timestamp
        from ..models.conversation import ConversationUpdate
        conversation_service.update_conversation(
            conversation_id=conversation.id,
            conversation_data=ConversationUpdate()
        )
        
        # Commit the session
        session.commit()
        
        return ChatResponse(
            response=ai_response,
            conversation_id=str(conversation.id),
            message_id=str(ai_msg_db.id)
        )
    
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log the error and raise an HTTP exception
        print(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")