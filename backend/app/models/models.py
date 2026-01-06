from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime

from ..db.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    language_preference = Column(String(10), nullable=True)
    channel = Column(String(50), default="web")
    created_at = Column(DateTime, default=datetime.utcnow)

    conversations = relationship("Conversation", back_populates="user")


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    started_at = Column(DateTime, default=datetime.utcnow)
    last_intent = Column(String(100), nullable=True)
    last_intent_confidence = Column(Float, nullable=True)
    is_active = Column(Boolean, default=True)

    user = relationship("User", back_populates="conversations")
    messages = relationship("ConversationMessage", back_populates="conversation")


class ConversationMessage(Base):
    __tablename__ = "conversation_messages"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"))
    sender = Column(String(20))  # 'user' or 'bot'
    message = Column(String(5000))  # Long text
    translated_text = Column(String(5000), nullable=True)
    detected_language = Column(String(10), nullable=True)
    intent = Column(String(100), nullable=True)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    conversation = relationship("Conversation", back_populates="messages")


class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"

    id = Column(Integer, primary_key=True, index=True)
    intent = Column(String(100), index=True)
    question_variants = Column(JSON)  # List of strings
    answer = Column(String(5000))
    base_language = Column(String(10), default="en")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class UnansweredQuery(Base):
    __tablename__ = "unanswered_queries"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String(1000), unique=True, index=True)
    detected_language = Column(String(10), nullable=True)
    frequency = Column(Integer, default=1)
    status = Column(String(20), default="pending")  # pending, resolved, ignored
    last_seen_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)


class AdminUser(Base):
    __tablename__ = "admin_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    password_hash = Column(String(255))
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class ModelTrainingLog(Base):
    __tablename__ = "model_training_logs"

    id = Column(Integer, primary_key=True, index=True)
    model_version = Column(String(50))
    trained_on = Column(DateTime, default=datetime.utcnow)
    data_size = Column(Integer)
    notes = Column(String(500), nullable=True)

