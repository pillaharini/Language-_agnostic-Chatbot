"""
Translation Service
Translates text between supported languages.
For production, integrate with Google Translate API or similar.
This is a lightweight fallback implementation.
"""
from typing import Optional

# Simple translation dictionary for common campus queries
# In production, use Google Translate API, Microsoft Translator, or similar

TRANSLATION_DICT = {
    # English to Hindi
    ("en", "hi"): {
        "fee": "शुल्क",
        "deadline": "अंतिम तिथि",
        "scholarship": "छात्रवृत्ति",
        "form": "फॉर्म",
        "timetable": "समयसारिणी",
        "exam": "परीक्षा",
        "result": "परिणाम",
    },
    # English to Telugu
    ("en", "te"): {
        "fee": "ఫీజు",
        "deadline": "చివరి తేదీ",
        "scholarship": "విద్యార్థి వేతనం",
        "form": "ఫారమ్",
        "timetable": "టైమ్ టేబుల్",
        "exam": "పరీక్ష",
        "result": "ఫలితం",
    },
    # English to Tamil
    ("en", "ta"): {
        "fee": "கட்டணம்",
        "deadline": "கடைசி தேதி",
        "scholarship": "உதவித்தொகை",
        "form": "படிவம்",
        "timetable": "நேர அட்டவணை",
        "exam": "தேர்வு",
        "result": "முடிவு",
    },
    # English to Kannada
    ("en", "kn"): {
        "fee": "ಶುಲ್ಕ",
        "deadline": "ಕೊನೆಯ ದಿನಾಂಕ",
        "scholarship": "ವಿದ್ಯಾರ್ಥಿ ವೇತನ",
        "form": "ಫಾರ್ಮ್",
        "timetable": "ಸಮಯ ಕೋಷ್ಟಕ",
        "exam": "ಪರೀಕ್ಷೆ",
        "result": "ಫಲಿತಾಂಶ",
    },
}


def translate_text(text: str, source_lang: str, target_lang: str) -> str:
    """
    Translate text from source_lang to target_lang.
    If source == target, returns original text.
    If translation unavailable, returns original text.
    For production: integrate with Google Translate API or similar.
    """
    if source_lang == target_lang:
        return text

    if source_lang == "en":
        # Try dictionary-based translation
        text_lower = text.lower()
        for key, value in TRANSLATION_DICT.get((source_lang, target_lang), {}).items():
            if key in text_lower:
                text = text.replace(key, value)
        return text

    # For non-English source, we'd need reverse mapping or API
    # For now, return as-is (in production, use API)
    return text


def translate_to_english(text: str, source_lang: str) -> str:
    """
    Translate any language to English for processing.
    This is a simplified version. In production, use translation API.
    """
    if source_lang == "en":
        return text

    # Simple dictionary-based reverse translation
    # In production, use a real API
    
    # 1. Reverse the dictionary for the source language
    reverse_dict = {}
    if ("en", source_lang) in TRANSLATION_DICT:
        for en_word, native_word in TRANSLATION_DICT[("en", source_lang)].items():
            reverse_dict[native_word] = en_word
            
    # 2. Replace known keywords
    text_lower = text.lower()
    for native, en in reverse_dict.items():
        if native in text_lower:
            # Simple replacement
            text = text.replace(native, en)
            
    return text

