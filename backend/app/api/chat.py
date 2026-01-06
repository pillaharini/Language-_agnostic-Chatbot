"""
Chat API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from ..db.session import get_db
from ..services.conversation_service import get_or_create_user, process_message

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    language_preference: Optional[str] = None
    channel: str = "web"
    user_id: Optional[int] = None


class ChatResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    detected_language: str
    requires_human: bool
    conversation_id: int


@router.post("/message", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    """
    Send a message to the chatbot.
    """
    try:
        # Get or create user
        if request.user_id:
            from ..models.models import User
            user = db.query(User).filter(User.id == request.user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
        else:
            user = get_or_create_user(
                db,
                language_preference=request.language_preference,
                channel=request.channel,
            )

        # Process message
        result = process_message(
            db,
            user.id,
            request.message,
            language_preference=request.language_preference,
        )

        return ChatResponse(
            response=result["message"],
            intent=result["intent"],
            confidence=result["confidence"],
            detected_language=result["detected_language"],
            requires_human=result["requires_human"],
            conversation_id=result["conversation_id"],
        )
    except Exception as e:
        import traceback
        with open("api_errors.log", "a") as f:
            f.write(f"\n\n--- Error at {datetime.utcnow()} ---\n")
            traceback.print_exc(file=f)
        print(f"Error processing message: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/conversation/{conversation_id}/history")
async def get_conversation_history(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    """Get conversation history."""
    from ..models.models import ConversationMessage

    messages = (
        db.query(ConversationMessage)
        .filter(ConversationMessage.conversation_id == conversation_id)
        .order_by(ConversationMessage.created_at.asc())
        .all()
    )

    return {
        "conversation_id": conversation_id,
        "messages": [
            {
                "id": msg.id,
                "sender": msg.sender,
                "message": msg.message,
                "timestamp": msg.created_at.isoformat(),
            }
            for msg in messages
        ],
    }

