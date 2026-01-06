"""
Knowledge Base Service
Manages FAQ and knowledge base entries.
Enhanced with fuzzy matching and auto-learning like ChatGPT/Gemini.
"""
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_
from difflib import SequenceMatcher
import re

from ..models.models import KnowledgeBase
from ..services.intent_classifier import classify_intent


def get_answer_by_intent(
    db: Session, intent: str, language: str = "en"
) -> Optional[str]:
    """
    Get answer for an intent from knowledge base.
    Returns answer in the requested language if available, else base language.
    """
    kb_entry = (
        db.query(KnowledgeBase)
        .filter(
            KnowledgeBase.intent == intent,
            KnowledgeBase.is_active == True,
        )
        .first()
    )

    if not kb_entry:
        return None

    # For now, return base answer (in production, translate if needed)
    return kb_entry.answer


def fuzzy_match_ratio(str1: str, str2: str) -> float:
    """Calculate similarity ratio between two strings (0.0 to 1.0)."""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()


def extract_keywords(text: str) -> List[str]:
    """Extract meaningful keywords from text."""
    # Remove common stop words
    stop_words = {"the", "a", "an", "is", "are", "was", "were", "be", "been", 
                  "have", "has", "had", "do", "does", "did", "will", "would",
                  "can", "could", "should", "may", "might", "must", "to", "of",
                  "in", "on", "at", "for", "with", "by", "from", "as", "and", "or"}
    
    # Extract words
    words = re.findall(r'\b\w+\b', text.lower())
    keywords = [w for w in words if w not in stop_words and len(w) > 2]
    return keywords


def search_knowledge_base(
    db: Session, query: str, language: str = "en", auto_learn: bool = True
) -> Tuple[Optional[KnowledgeBase], float, Optional[str]]:
    """
    Search knowledge base with intelligent fuzzy matching.
    Returns: (best_match, confidence_score, matched_keyword)
    If auto_learn is True, automatically adds new keywords to question_variants.
    """
    query_lower = query.lower().strip()
    query_keywords = extract_keywords(query)
    
    # Step 1: Try intent classification first
    intent, intent_confidence = classify_intent(query, language)
    
    best_match = None
    best_score = 0.0
    matched_keyword = None
    
    # Step 2: Search by intent if confidence is reasonable
    if intent_confidence > 0.4:  # Raised threshold
        kb_entry = (
            db.query(KnowledgeBase)
            .filter(
                KnowledgeBase.intent == intent,
                KnowledgeBase.is_active == True,
            )
            .first()
        )
        if kb_entry:
            # Check fuzzy match with question variants
            variants = kb_entry.question_variants or []
            max_variant_score = 0.0
            best_variant = None
            
            for variant in variants:
                variant_lower = variant.lower()
                # Exact match
                if variant_lower == query_lower:
                    score = 1.0
                elif variant_lower in query_lower or query_lower in variant_lower:
                    # Substring match - proportional score based on length ratio
                    len_ratio = min(len(query_lower), len(variant_lower)) / max(len(query_lower), len(variant_lower))
                    score = 0.8 * len_ratio
                # Fuzzy match
                else:
                    score = fuzzy_match_ratio(query_lower, variant_lower)
                    # Also check if keywords match
                    variant_keywords = extract_keywords(variant)
                    if variant_keywords:
                        keyword_overlap = len(set(query_keywords) & set(variant_keywords))
                        if keyword_overlap > 0:
                            score += 0.1 * keyword_overlap  # Reduced boost
                
                score = min(score, 1.0)  # Cap at 1.0
                if score > max_variant_score:
                    max_variant_score = score
                    best_variant = variant
            
            if max_variant_score > 0.5:  # Raised threshold
                best_match = kb_entry
                # Combine intent confidence and variant match score
                combined_score = (intent_confidence * 0.3) + (max_variant_score * 0.7)
                best_score = min(combined_score, 1.0)  # Cap at 1.0
                matched_keyword = best_variant
    
    # Step 3: If no match by intent, do fuzzy search across all entries
    if not best_match or best_score < 0.6:  # Higher requirement
        all_entries = db.query(KnowledgeBase).filter(KnowledgeBase.is_active == True).all()
        
        for entry in all_entries:
            variants = entry.question_variants or []
            entry_best_score = 0.0
            entry_best_variant = None
            
            for variant in variants:
                variant_lower = variant.lower()
                
                # Exact match
                if variant_lower == query_lower:
                    score = 1.0
                # Substring match
                elif variant_lower in query_lower or query_lower in variant_lower:
                     # Only count if length is significant
                     if len(query_lower) > 4:
                         len_ratio = min(len(query_lower), len(variant_lower)) / max(len(query_lower), len(variant_lower))
                         score = 0.75 * len_ratio
                     else:
                         score = 0.0
                # Fuzzy similarity
                else:
                    score = fuzzy_match_ratio(query_lower, variant_lower)
                    # Keyword overlap bonus
                    variant_keywords = extract_keywords(variant)
                    if variant_keywords:
                        keyword_overlap = len(set(query_keywords) & set(variant_keywords))
                        if keyword_overlap > 0:
                            score += 0.1 * min(keyword_overlap, 2)  # Cap bonuses
                
                # Also check individual keywords
                # Removed aggressive keyword boosting loop
                
                score = min(score, 1.0)  # Cap at 1.0
                
                if score > entry_best_score:
                    entry_best_score = score
                    entry_best_variant = variant
            
            if entry_best_score > best_score and entry_best_score > 0.65:  # High threshold for random match
                best_match = entry
                best_score = entry_best_score
                matched_keyword = entry_best_variant
    
    # Step 4: Auto-learning - if we found a good match, add new keywords
    if auto_learn and best_match and best_score > 0.4:  # Lower threshold for auto-learning
        # Extract new words from query that aren't in existing variants
        existing_variants = [v.lower() for v in (best_match.question_variants or [])]
        query_words = re.findall(r'\b\w+\b', query_lower)
        
        # Find new meaningful words (not in existing variants)
        new_words = []
        for word in query_words:
            if len(word) > 3:  # Only meaningful words
                word_found = False
                for variant in existing_variants:
                    if word in variant or variant in word:
                        word_found = True
                        break
                if not word_found:
                    new_words.append(word)
        
        # If we found new words and they're similar to existing variants, add them
        if new_words and best_score > 0.5:  # Lower threshold
            # Create new variant from query (if it's different enough)
            query_clean = query.strip()
            if query_clean not in (best_match.question_variants or []):
                # Check if query is similar to any existing variant
                is_similar = False
                for variant in existing_variants:
                    if fuzzy_match_ratio(query_clean.lower(), variant) > 0.8:
                        is_similar = True
                        break
                
                # If not too similar, add as new variant
                if not is_similar:
                    updated_variants = list(best_match.question_variants or [])
                    updated_variants.append(query_clean)
                    best_match.question_variants = updated_variants
                    db.commit()
    
    return best_match, best_score, matched_keyword


def add_knowledge_entry(
    db: Session,
    intent: str,
    question_variants: List[str],
    answer: str,
    base_language: str = "en",
) -> KnowledgeBase:
    """Add a new knowledge base entry."""
    kb_entry = KnowledgeBase(
        intent=intent,
        question_variants=question_variants,
        answer=answer,
        base_language=base_language,
        is_active=True,
    )
    db.add(kb_entry)
    db.commit()
    db.refresh(kb_entry)
    return kb_entry


def update_knowledge_entry(
    db: Session,
    kb_id: int,
    intent: Optional[str] = None,
    question_variants: Optional[List[str]] = None,
    answer: Optional[str] = None,
) -> Optional[KnowledgeBase]:
    """Update an existing knowledge base entry."""
    kb_entry = db.query(KnowledgeBase).filter(KnowledgeBase.id == kb_id).first()
    if not kb_entry:
        return None

    if intent:
        kb_entry.intent = intent
    if question_variants:
        kb_entry.question_variants = question_variants
    if answer:
        kb_entry.answer = answer

    from datetime import datetime
    kb_entry.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(kb_entry)
    return kb_entry

