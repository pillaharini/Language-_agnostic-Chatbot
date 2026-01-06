"""
Conversation Service
Handles chat interactions, logging, and response generation.
"""
from typing import Optional, Dict
from sqlalchemy.orm import Session
from datetime import datetime

from ..models.models import (
    User,
    Conversation,
    ConversationMessage,
    UnansweredQuery,
)
from ..core.config import settings
from ..services.language_detector import detect_language
from ..services.translator import translate_to_english
from ..services.intent_classifier import classify_intent
from ..services.context_manager import ContextManager
from ..services.knowledge_base_service import get_answer_by_intent, search_knowledge_base

context_manager = ContextManager()


def get_or_create_user(
    db: Session, language_preference: Optional[str] = None, channel: str = "web"
) -> User:
    """Get or create a user."""
    # For simplicity, create a new user each time (in production, use session/cookies)
    user = User(language_preference=language_preference, channel=channel)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_or_create_conversation(db: Session, user_id: int) -> Conversation:
    """Get active conversation or create new one."""
    conversation = (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id, Conversation.is_active == True)
        .first()
    )

    if not conversation:
        conversation = Conversation(user_id=user_id, is_active=True)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    return conversation


def process_message(
    db: Session,
    user_id: int,
    message: str,
    language_preference: Optional[str] = None,
) -> Dict:
    """
    Process a user message and generate response.
    Returns response dict with message, intent, confidence, etc.
    """
    # Detect language
    detected_lang = detect_language(message)

    # Translate to English for processing
    translated_text = translate_to_english(message, detected_lang)

    # Get or create conversation
    conversation = get_or_create_conversation(db, user_id)

    # Check context for follow-up
    context = context_manager.get_context(conversation.id)
    resolved_query = context_manager.resolve_follow_up(conversation.id, translated_text)

    if resolved_query:
        query_to_process = resolved_query
    else:
        query_to_process = translated_text

    # Classify intent
    intent, confidence = classify_intent(query_to_process, detected_lang)

    # Log user message
    user_msg = ConversationMessage(
        conversation_id=conversation.id,
        sender="user",
        message=message,
        detected_language=detected_lang,
        translated_text=translated_text,
        intent=intent,
        confidence=confidence,
    )
    db.add(user_msg)

    # Update conversation
    conversation.last_intent = intent
    conversation.last_intent_confidence = confidence

    # Generate response
    response_text = None
    requires_human = False

    # Use intelligent fuzzy matching with auto-learning
    CONF_THRESHOLD = 0.45  # Higher threshold to avoid false positives and allow AI fallback

    # Get answer from knowledge base with fuzzy matching and auto-learning
    kb_entry, kb_confidence, matched_keyword = search_knowledge_base(
        db, query_to_process, detected_lang, auto_learn=True
    )
    
    if kb_entry and kb_confidence >= CONF_THRESHOLD:
        response_text = kb_entry.answer
        # Update confidence to the better one
        confidence = max(confidence, kb_confidence)
        # Update intent to match the found knowledge base entry
        intent = kb_entry.intent
    elif confidence >= CONF_THRESHOLD:
        # Try by intent as fallback
        response_text = get_answer_by_intent(db, intent, detected_lang)

    # If no answer found
    if not response_text:
        # Try GROQ API as smart fallback
        from ..services.groq_service import groq_service
        
        system_prompt = (
            "You are a helpful, polite, and intelligent campus assistant for a college. "
            "Your name is 'CampusBot'. "
            "You assist students with queries about fees, scholarships, timetables, exams, admission, etc. "
            "If you don't know the exact answer, politely guide them to contact the college office. "
            "Answer concisely and professionally. "
            "If the user speaks a language other than English, reply in that same language."
        )
        
        groq_response = groq_service.get_response(message, system_prompt)
        
        if groq_response:
            response_text = groq_response
            intent = "ai_fallback"
            confidence = 0.8  # AI confidence
            requires_human = False  # AI handled it
        else:
            # GROQ failed or not configured, use static fallback
            response_text = (
                "I'm sorry, I couldn't find a specific answer to your question. "
                "Please contact the office directly for assistance. "
                "Email: office@college.edu | Phone: +91-XXX-XXXX"
            )
            requires_human = True

        # Log as unanswered if GROQ didn't answer well or configured to log everything
        # For now, we still log it as 'pending' review so admin can see what AI is answering
        unanswered = (
            db.query(UnansweredQuery)
            .filter(UnansweredQuery.question == message)
            .first()
        )
        if unanswered:
            unanswered.frequency += 1
            unanswered.last_seen_at = datetime.utcnow()
        else:
            unanswered = UnansweredQuery(
                question=message,
                detected_language=detected_lang,
                frequency=1,
                status="pending",
            )
            db.add(unanswered)

    # Translate response back to user's language if needed
    if detected_lang != "en" and response_text:
        # In production, translate response_text to detected_lang
        # For now, keep in English (or use translation service)
        pass

    # Log bot response
    bot_msg = ConversationMessage(
        conversation_id=conversation.id,
        sender="bot",
        message=response_text,
        detected_language=detected_lang,
        intent=intent,
        confidence=confidence,
    )
    db.add(bot_msg)

    # Update context
    context_manager.update_context(
        conversation.id,
        intent=intent,
        last_message=message,
    )

    db.commit()

    return {
        "message": response_text,
        "intent": intent,
        "confidence": confidence,
        "detected_language": detected_lang,
        "requires_human": requires_human,
        "conversation_id": conversation.id,
    }

