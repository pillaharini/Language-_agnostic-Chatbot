"""
Context Management Service
Manages conversation context across multiple turns.
"""
from typing import Dict, Optional, List
from datetime import datetime, timedelta


class ContextManager:
    """
    Manages conversation context to handle follow-up questions.
    """

    def __init__(self, context_ttl_minutes: int = 30):
        """
        Initialize context manager.
        context_ttl_minutes: How long to keep context active (default 30 minutes)
        """
        self.context_ttl_minutes = context_ttl_minutes
        self.contexts: Dict[int, Dict] = {}  # conversation_id -> context

    def get_context(self, conversation_id: int) -> Optional[Dict]:
        """Get active context for a conversation."""
        context = self.contexts.get(conversation_id)
        if not context:
            return None

        # Check if context expired
        if datetime.utcnow() > context.get("expires_at", datetime.utcnow()):
            self.clear_context(conversation_id)
            return None

        return context

    def update_context(
        self,
        conversation_id: int,
        intent: str,
        entities: Optional[Dict] = None,
        last_message: Optional[str] = None,
    ):
        """
        Update context for a conversation.
        entities: Extracted entities (e.g., {"topic": "fee", "date": "september"})
        """
        context = self.contexts.get(conversation_id, {})
        context.update({
            "last_intent": intent,
            "last_entities": entities or {},
            "last_message": last_message,
            "updated_at": datetime.utcnow(),
            "expires_at": datetime.utcnow() + timedelta(minutes=self.context_ttl_minutes),
        })
        self.contexts[conversation_id] = context

    def clear_context(self, conversation_id: int):
        """Clear context for a conversation."""
        if conversation_id in self.contexts:
            del self.contexts[conversation_id]

    def resolve_follow_up(self, conversation_id: int, current_text: str) -> Optional[str]:
        """
        Resolve follow-up questions using context.
        Returns resolved query text if context helps, None otherwise.
        """
        context = self.get_context(conversation_id)
        if not context:
            return None

        last_intent = context.get("last_intent")
        if not last_intent:
            return None

        # Common follow-up patterns
        follow_up_keywords = {
            "fee_deadline": ["late", "penalty", "extension", "what about", "how much"],
            "scholarship_info": ["when", "how to", "where", "link", "form"],
            "timetable": ["tomorrow", "next week", "change", "update"],
        }

        current_lower = current_text.lower()
        keywords = follow_up_keywords.get(last_intent, [])

        # If current query seems like a follow-up
        if any(kw in current_lower for kw in keywords):
            # Return context-aware query
            return f"{last_intent} {current_text}"

        return None

