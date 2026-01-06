"""
Integration endpoints for WhatsApp, Telegram, etc.
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from ..db.session import get_db
from ..services.conversation_service import get_or_create_user, process_message

router = APIRouter()


class WebhookRequest(BaseModel):
    platform: str  # whatsapp, telegram, etc.
    user_id: Optional[str] = None
    message: str
    language_preference: Optional[str] = None


class WebhookResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    detected_language: str
    requires_human: bool


@router.post("/webhook")
async def handle_webhook(
    request: WebhookRequest,
    db: Session = Depends(get_db),
):
    """
    Generic webhook endpoint for messaging platforms.
    """
    try:
        # Get or create user
        user = get_or_create_user(
            db,
            language_preference=request.language_preference,
            channel=request.platform,
        )

        # Process message
        result = process_message(
            db,
            user.id,
            request.message,
            language_preference=request.language_preference,
        )

        return WebhookResponse(
            response=result["message"],
            intent=result["intent"],
            confidence=result["confidence"],
            detected_language=result["detected_language"],
            requires_human=result["requires_human"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/whatsapp")
async def whatsapp_webhook(
    request: Request,
    db: Session = Depends(get_db),
):
    """
    WhatsApp Business API webhook.
    Format depends on WhatsApp Business API structure.
    """
    # This is a placeholder - actual implementation depends on WhatsApp Business API format
    try:
        body = await request.json()
        # Extract message from WhatsApp webhook format
        message_text = body.get("messages", [{}])[0].get("text", {}).get("body", "")
        from_number = body.get("messages", [{}])[0].get("from", "")

        if not message_text:
            return {"status": "ok"}

        user = get_or_create_user(db, channel="whatsapp")
        result = process_message(db, user.id, message_text)

        # Return in WhatsApp format (would need to send via WhatsApp API)
        return {
            "to": from_number,
            "text": {"body": result["message"]},
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


@router.post("/telegram")
async def telegram_webhook(
    request: Request,
    db: Session = Depends(get_db),
):
    """
    Telegram Bot API webhook.
    """
    try:
        body = await request.json()
        message = body.get("message", {})
        message_text = message.get("text", "")
        chat_id = message.get("chat", {}).get("id")

        if not message_text:
            return {"status": "ok"}

        user = get_or_create_user(db, channel="telegram")
        result = process_message(db, user.id, message_text)

        # Return in Telegram format (would need to send via Telegram Bot API)
        return {
            "method": "sendMessage",
            "chat_id": chat_id,
            "text": result["message"],
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

