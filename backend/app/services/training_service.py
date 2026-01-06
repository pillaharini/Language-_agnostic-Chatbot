"""
Auto-Training Service
Handles automatic model training from unanswered queries.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from datetime import datetime

from ..models.models import (
    UnansweredQuery,
    KnowledgeBase,
    ModelTrainingLog,
)
from ..services.intent_classifier import classify_intent


def train_from_unanswered(
    db: Session,
    unanswered_id: int,
    intent: str,
    answer: str,
    question_variants: Optional[List[str]] = None,
) -> bool:
    """
    Train model by adding an unanswered query to knowledge base.
    Returns True if successful.
    """
    unanswered = db.query(UnansweredQuery).filter(UnansweredQuery.id == unanswered_id).first()
    if not unanswered:
        return False

    # Add to knowledge base
    kb_entry = KnowledgeBase(
        intent=intent,
        question_variants=question_variants or [unanswered.question],
        answer=answer,
        base_language=unanswered.detected_language or "en",
        is_active=True,
    )
    db.add(kb_entry)

    # Mark unanswered as trained
    unanswered.status = "trained"
    db.commit()

    return True


def get_pending_unanswered_queries(db: Session, limit: int = 50) -> List[UnansweredQuery]:
    """Get pending unanswered queries for admin review."""
    return (
        db.query(UnansweredQuery)
        .filter(UnansweredQuery.status == "pending")
        .order_by(UnansweredQuery.frequency.desc(), UnansweredQuery.last_seen_at.desc())
        .limit(limit)
        .all()
    )


def log_training(
    db: Session,
    model_version: str,
    data_size: int,
    notes: Optional[str] = None,
) -> ModelTrainingLog:
    """Log a training event."""
    log = ModelTrainingLog(
        model_version=model_version,
        trained_on=datetime.utcnow(),
        data_size=data_size,
        notes=notes,
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def get_latest_model_version(db: Session) -> str:
    """Get the latest model version."""
    latest = (
        db.query(ModelTrainingLog)
        .order_by(ModelTrainingLog.trained_on.desc())
        .first()
    )
    if latest:
        return latest.model_version
    return "v1.0"

