"""
Language Detection Service
Detects the language of user input automatically.
"""
from typing import Optional
import re

# Lightweight language detection using patterns and keywords
# For production, consider using langdetect or polyglot libraries

LANGUAGE_KEYWORDS = {
    "en": [
        "the", "is", "are", "what", "when", "where", "how", "fee", "deadline",
        "scholarship", "form", "timetable", "exam", "result"
    ],
    "hi": [
        "क्या", "कब", "कहाँ", "कैसे", "शुल्क", "अंतिम", "तिथि", "छात्रवृत्ति",
        "फॉर्म", "समयसारिणी", "परीक्षा", "परिणाम"
    ],
    "te": [
        "ఏమి", "ఎప్పుడు", "ఎక్కడ", "ఎలా", "ఫీజు", "చివరి", "తేదీ", "విద్యార్థి",
        "వేతనం", "ఫారమ్", "టైమ్ టేబుల్", "పరీక్ష", "ఫలితం"
    ],
    "ta": [
        "என்ன", "எப்போது", "எங்கே", "எப்படி", "கட்டணம்", "கடைசி", "தேதி",
        "உதவித்தொகை", "படிவம்", "நேர அட்டவணை", "தேர்வு", "முடிவு"
    ],
    "kn": [
        "ಏನು", "ಎಂದು", "ಎಲ್ಲಿ", "ಹೇಗೆ", "ಶುಲ್ಕ", "ಕೊನೆಯ", "ದಿನಾಂಕ", "ವಿದ್ಯಾರ್ಥಿ",
        "ವೇತನ", "ಫಾರ್ಮ್", "ಸಮಯ ಕೋಷ್ಟಕ", "ಪರೀಕ್ಷೆ", "ಫಲಿತಾಂಶ"
    ],
}

LANGUAGE_SCRIPTS = {
    "hi": r"[\u0900-\u097F]",  # Devanagari
    "te": r"[\u0C00-\u0C7F]",  # Telugu
    "ta": r"[\u0B80-\u0BFF]",  # Tamil
    "kn": r"[\u0C80-\u0CFF]",  # Kannada
}


def detect_language(text: str) -> str:
    """
    Detect language from input text.
    Returns language code: 'en', 'hi', 'te', 'ta', 'kn'
    Defaults to 'en' if uncertain.
    """
    if not text or not text.strip():
        return "en"

    text_lower = text.lower().strip()

    # First check for script-based detection (most reliable for Indian languages)
    for lang_code, script_pattern in LANGUAGE_SCRIPTS.items():
        if re.search(script_pattern, text):
            return lang_code

    # Then check for keyword matches
    lang_scores = {lang: 0 for lang in LANGUAGE_KEYWORDS.keys()}

    for lang, keywords in LANGUAGE_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                lang_scores[lang] += 1

    # If English keywords dominate, return English
    if lang_scores["en"] > 0 and max(lang_scores.values()) == lang_scores["en"]:
        return "en"

    # Return language with highest score, default to English
    detected = max(lang_scores.items(), key=lambda x: x[1])[0]
    return detected if lang_scores[detected] > 0 else "en"


def is_valid_language(lang_code: str) -> bool:
    """Check if language code is supported."""
    return lang_code in ["en", "hi", "te", "ta", "kn"]

