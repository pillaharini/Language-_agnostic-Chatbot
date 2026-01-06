"""
Admin API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional

from ..db.session import get_db
from ..models.models import AdminUser
from ..core.security import verify_password, create_access_token
from ..services.knowledge_base_service import (
    add_knowledge_entry,
    update_knowledge_entry,
    search_knowledge_base,
)
from ..services.training_service import (
    train_from_unanswered,
    get_pending_unanswered_queries,
    log_training,
    get_latest_model_version,
)

router = APIRouter()


class KnowledgeBaseEntry(BaseModel):
    intent: str
    question_variants: List[str]
    answer: str
    base_language: str = "en"


class UpdateKnowledgeEntry(BaseModel):
    intent: Optional[str] = None
    question_variants: Optional[List[str]] = None
    answer: Optional[str] = None


class TrainQueryRequest(BaseModel):
    unanswered_id: int
    intent: str
    answer: str
    question_variants: Optional[List[str]] = None


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str


@router.post("/login", response_model=LoginResponse)
async def admin_login(
    login_data: LoginRequest,
    db: Session = Depends(get_db),
):
    """Admin login endpoint."""
    # Trim username to handle whitespace
    username = login_data.username.strip()
    password = login_data.password
    
    # Find admin user
    admin_user = (
        db.query(AdminUser)
        .filter(AdminUser.username == username)
        .first()
    )
    
    if not admin_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    
    # Verify password
    if not verify_password(password, admin_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    
    # Create access token
    access_token = create_access_token(subject=str(admin_user.id))
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "username": admin_user.username,
    }


@router.get("/knowledge-base")
async def list_knowledge_base(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
):
    """List all knowledge base entries."""
    from ..models.models import KnowledgeBase

    entries = (
        db.query(KnowledgeBase)
        .filter(KnowledgeBase.is_active == True)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "total": len(entries),
        "entries": [
            {
                "id": entry.id,
                "intent": entry.intent,
                "question_variants": entry.question_variants,
                "answer": entry.answer,
                "base_language": entry.base_language,
                "created_at": entry.created_at.isoformat(),
                "updated_at": entry.updated_at.isoformat(),
            }
            for entry in entries
        ],
    }


@router.post("/knowledge-base")
async def create_knowledge_entry(
    entry: KnowledgeBaseEntry,
    db: Session = Depends(get_db),
):
    """Create a new knowledge base entry."""
    kb_entry = add_knowledge_entry(
        db,
        entry.intent,
        entry.question_variants,
        entry.answer,
        entry.base_language,
    )
    return {
        "id": kb_entry.id,
        "intent": kb_entry.intent,
        "message": "Knowledge base entry created successfully",
    }


@router.put("/knowledge-base/{kb_id}")
async def update_knowledge_entry_endpoint(
    kb_id: int,
    entry: UpdateKnowledgeEntry,
    db: Session = Depends(get_db),
):
    """Update a knowledge base entry."""
    kb_entry = update_knowledge_entry(
        db,
        kb_id,
        entry.intent,
        entry.question_variants,
        entry.answer,
    )
    if not kb_entry:
        raise HTTPException(status_code=404, detail="Knowledge base entry not found")
    return {"message": "Knowledge base entry updated successfully"}


@router.delete("/knowledge-base/{kb_id}")
async def delete_knowledge_entry(
    kb_id: int,
    db: Session = Depends(get_db),
):
    """Soft delete a knowledge base entry."""
    from ..models.models import KnowledgeBase

    kb_entry = db.query(KnowledgeBase).filter(KnowledgeBase.id == kb_id).first()
    if not kb_entry:
        raise HTTPException(status_code=404, detail="Knowledge base entry not found")

    kb_entry.is_active = False
    db.commit()
    return {"message": "Knowledge base entry deleted successfully"}


@router.get("/unanswered-queries")
async def list_unanswered_queries(
    db: Session = Depends(get_db),
    status: Optional[str] = "pending",
    limit: int = 50,
):
    """List unanswered queries."""
    if status == "pending":
        queries = get_pending_unanswered_queries(db, limit)
    else:
        from ..models.models import UnansweredQuery
        queries = (
            db.query(UnansweredQuery)
            .filter(UnansweredQuery.status == status)
            .order_by(UnansweredQuery.frequency.desc())
            .limit(limit)
            .all()
        )

    return {
        "total": len(queries),
        "queries": [
            {
                "id": q.id,
                "question": q.question,
                "detected_language": q.detected_language,
                "frequency": q.frequency,
                "status": q.status,
                "last_seen_at": q.last_seen_at.isoformat(),
            }
            for q in queries
        ],
    }


@router.post("/train-query")
async def train_query(
    request: TrainQueryRequest,
    db: Session = Depends(get_db),
):
    """Train model from an unanswered query."""
    success = train_from_unanswered(
        db,
        request.unanswered_id,
        request.intent,
        request.answer,
        request.question_variants,
    )
    if not success:
        raise HTTPException(status_code=404, detail="Unanswered query not found")

    # Log training
    model_version = get_latest_model_version(db)
    # Increment version
    version_parts = model_version.split(".")
    if len(version_parts) == 2:
        new_version = f"{version_parts[0]}.{int(version_parts[1]) + 1}"
    else:
        new_version = "v1.1"

    log_training(db, new_version, 1, f"Trained from unanswered query {request.unanswered_id}")

    return {"message": "Query trained successfully", "model_version": new_version}


@router.get("/training-logs")
async def get_training_logs(
    db: Session = Depends(get_db),
    limit: int = 20,
):
    """Get training logs."""
    from ..models.models import ModelTrainingLog

    logs = (
        db.query(ModelTrainingLog)
        .order_by(ModelTrainingLog.trained_on.desc())
        .limit(limit)
        .all()
    )

    return {
        "logs": [
            {
                "id": log.id,
                "model_version": log.model_version,
                "trained_on": log.trained_on.isoformat(),
                "data_size": log.data_size,
                "notes": log.notes,
            }
            for log in logs
        ],
    }


@router.get("/analytics")
async def get_analytics(
    db: Session = Depends(get_db),
):
    """Get comprehensive analytics data."""
    from ..models.models import (
        Conversation,
        ConversationMessage,
        UnansweredQuery,
        KnowledgeBase,
        User,
    )
    from sqlalchemy import func, desc
    from datetime import datetime, timedelta

    # Basic stats
    total_conversations = db.query(Conversation).count()
    total_messages = db.query(ConversationMessage).count()
    pending_unanswered = db.query(UnansweredQuery).filter(UnansweredQuery.status == "pending").count()
    total_kb_entries = db.query(KnowledgeBase).filter(KnowledgeBase.is_active == True).count()
    total_users = db.query(User).count()

    # Language distribution
    language_stats = (
        db.query(
            ConversationMessage.detected_language,
            func.count(ConversationMessage.id).label('count')
        )
        .filter(ConversationMessage.sender == "user")
        .group_by(ConversationMessage.detected_language)
        .all()
    )
    language_distribution = {lang: count for lang, count in language_stats if lang}

    # Intent distribution
    intent_stats = (
        db.query(
            ConversationMessage.intent,
            func.count(ConversationMessage.id).label('count')
        )
        .filter(ConversationMessage.intent.isnot(None))
        .filter(ConversationMessage.intent != "unknown")
        .group_by(ConversationMessage.intent)
        .order_by(desc('count'))
        .limit(10)
        .all()
    )
    intent_distribution = {intent: count for intent, count in intent_stats}

    # Most asked unanswered queries
    top_unanswered = (
        db.query(UnansweredQuery)
        .filter(UnansweredQuery.status == "pending")
        .order_by(desc(UnansweredQuery.frequency))
        .limit(5)
        .all()
    )
    top_unanswered_list = [
        {
            "question": q.question,
            "frequency": q.frequency,
            "language": q.detected_language,
        }
        for q in top_unanswered
    ]

    # Daily message count (last 7 days)
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    daily_messages = (
        db.query(
            func.date(ConversationMessage.created_at).label('date'),
            func.count(ConversationMessage.id).label('count')
        )
        .filter(ConversationMessage.created_at >= seven_days_ago)
        .group_by(func.date(ConversationMessage.created_at))
        .order_by('date')
        .all()
    )
    daily_stats = [{"date": str(date), "count": count} for date, count in daily_messages]

    # Average confidence score
    avg_confidence = (
        db.query(func.avg(ConversationMessage.confidence))
        .filter(ConversationMessage.confidence.isnot(None))
        .scalar()
    ) or 0.0

    # Response accuracy (messages with confidence > 0.5)
    high_confidence_messages = (
        db.query(ConversationMessage)
        .filter(ConversationMessage.confidence > 0.5)
        .count()
    )
    response_accuracy = (high_confidence_messages / total_messages * 100) if total_messages > 0 else 0

    return {
        "total_conversations": total_conversations,
        "total_messages": total_messages,
        "total_users": total_users,
        "pending_unanswered_queries": pending_unanswered,
        "total_knowledge_base_entries": total_kb_entries,
        "language_distribution": language_distribution,
        "intent_distribution": intent_distribution,
        "top_unanswered_queries": top_unanswered_list,
        "daily_stats": daily_stats,
        "average_confidence": round(float(avg_confidence), 2),
        "response_accuracy": round(response_accuracy, 2),
    }

