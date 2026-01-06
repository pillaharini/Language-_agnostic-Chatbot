from datetime import datetime
from typing import List, Optional, Any

from pydantic import BaseModel


class UserCreate(BaseModel):
    language_preference: Optional[str] = None
    channel: Optional[str] = "web"


class UserOut(BaseModel):
    id: int
    language_preference: Optional[str]
    channel: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class ConversationCreate(BaseModel):
    user_id: int


class ConversationOut(BaseModel):
    id: int
    user_id: int
    started_at: datetime
    last_intent: Optional[str]
    last_intent_confidence: Optional[float]
    is_active: bool

    class Config:
        from_attributes = True


class ChatMessageIn(BaseModel):
    conversation_id: Optional[int] = None
    user_id: Optional[int] = None
    message: str
    channel: Optional[str] = "web"


class ChatMessageOut(BaseModel):
    reply: str
    detected_language: str
    intent: Optional[str]
    confidence: Optional[float]
    human_fallback: bool = False
    conversation_id: int


class KnowledgeBaseItemBase(BaseModel):
    intent: str
    question_variants: List[str]
    answer: str
    base_language: str = "en"
    is_active: bool = True


class KnowledgeBaseItemCreate(KnowledgeBaseItemBase):
    pass


class KnowledgeBaseItemUpdate(BaseModel):
    intent: Optional[str] = None
    question_variants: Optional[List[str]] = None
    answer: Optional[str] = None
    base_language: Optional[str] = None
    is_active: Optional[bool] = None


class KnowledgeBaseItemOut(KnowledgeBaseItemBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UnansweredQueryOut(BaseModel):
    id: int
    question: str
    detected_language: Optional[str]
    frequency: int
    status: str
    last_seen_at: datetime

    class Config:
        from_attributes = True


class AdminUserCreate(BaseModel):
    username: str
    password: str
    is_superuser: bool = False


class AdminUserOut(BaseModel):
    id: int
    username: str
    is_superuser: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ModelTrainingLogOut(BaseModel):
    id: int
    model_version: str
    trained_on: datetime
    data_size: int
    notes: Optional[str]

    class Config:
        from_attributes = True


class ChatLogFilter(BaseModel):
    user_id: Optional[int] = None
    channel: Optional[str] = None
    language: Optional[str] = None
    intent: Optional[str] = None


class ChatLogItem(BaseModel):
    conversation_id: int
    user_id: int
    sender: str
    message: str
    detected_language: Optional[str]
    intent: Optional[str]
    confidence: Optional[float]
    created_at: datetime
    meta: Optional[Any]


