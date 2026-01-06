"""
Intent Classification Service
Classifies user queries into intents using NLP.
"""
from typing import Dict, Tuple, Optional
import re
from collections import Counter

# Intent patterns and keywords
INTENT_PATTERNS = {
    "fee_deadline": {
        "keywords": ["fee", "deadline", "last date", "payment", "शुल्क", "अंतिम तिथि", 
                    "ఫీజు", "చివరి తేదీ", "கட்டணம்", "ಕೊನೆಯ ದಿನಾಂಕ"],
        "patterns": [r"fee.*date", r"deadline", r"last.*date", r"payment.*date"]
    },
    "scholarship_info": {
        "keywords": ["scholarship", "form", "apply", "छात्रवृत्ति", "फॉर्म", 
                    "విద్యార్థి వేతనం", "ఫారమ్", "உதவித்தொகை", "ವಿದ್ಯಾರ್ಥಿ ವೇತನ"],
        "patterns": [r"scholarship", r"scholarship.*form", r"apply.*scholarship"]
    },
    "timetable": {
        "keywords": ["timetable", "schedule", "class", "समयसारिणी", "टाइमटेबल",
                    "టైమ్ టేబుల్", "நேர அட்டவணை", "ಸಮಯ ಕೋಷ್ಟಕ"],
        "patterns": [r"timetable", r"schedule", r"class.*time"]
    },
    "exam_info": {
        "keywords": ["exam", "examination", "test", "परीक्षा", "परीक्षा",
                    "పరీక్ష", "தேர்வு", "ಪರೀಕ್ಷೆ"],
        "patterns": [r"exam", r"examination", r"test.*date"]
    },
    "result": {
        "keywords": ["result", "marks", "grade", "परिणाम", "अंक",
                    "ఫలితం", "முடிவு", "ಫಲಿತಾಂಶ"],
        "patterns": [r"result", r"marks", r"grade"]
    },
    "admission": {
        "keywords": ["admission", "apply", "enrollment", "प्रवेश", "आवेदन",
                    "ప్రవేశం", "சேர்க்கை", "ಪ್ರವೇಶ"],
        "patterns": [r"admission", r"apply.*admission", r"enrollment"]
    },
    "greeting": {
        "keywords": ["hello", "hi", "hey", "namaste", "नमस्ते", "హలో", "வணக்கம்", "ನಮಸ್ಕಾರ"],
        "patterns": [r"hello", r"hi", r"hey", r"namaste"]
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "thanks", "thank you", "धन्यवाद", 
                    "ధన్యవాదాలు", "நன்றி", "ಧನ್ಯವಾದಗಳು"],
        "patterns": [r"bye", r"goodbye", r"thanks", r"thank.*you"]
    },
    "late_fee": {
        "keywords": ["late fee", "late payment", "penalty", "देर से शुल्क", 
                    "తామతం", "தாமத கட்டணம்", "ವಿಳಂಬ ಶುಲ್ಕ"],
        "patterns": [r"late.*fee", r"penalty", r"late.*payment"]
    },
    "library": {
        "keywords": ["library", "books", "लाइब्रेरी", "पुस्तकालय", 
                    "లైబ్రరీ", "గ్రంథాలయం", "நூலகம்", "லைப்ரரி", "ಗ್ರಂಥಾಲಯ"],
        "patterns": [r"library", r"books", r"library.*timing"]
    },
    "hostel": {
        "keywords": ["hostel", "dormitory", "छात्रावास", "हॉस्टल", 
                    "హాస్టల్", "వసతి", "விடுதி", "ஹாஸ్టல்", "ವಸತಿ", "ಹಾಸ್ಟೆಲ್"],
        "patterns": [r"hostel", r"dormitory", r"hostel.*facility"]
    },
    "contact": {
        "keywords": ["contact", "phone", "email", "address", "संपर्क", "फोन", 
                    "కాంటాక్ట్", "ఫోన్", "தொடர்பு", "தொலைபேசி", "ಸಂಪರ್ಕ", "ಫೋನ್"],
        "patterns": [r"contact", r"phone.*number", r"email", r"address"]
    },
    "attendance": {
        "keywords": ["attendance", "present", "उपस्थिति", "हाजिरी", 
                    "హాజరు", "வருகை", "ಹಾಜರಾತಿ"],
        "patterns": [r"attendance", r"present.*percentage", r"attendance.*percentage"]
    },
    "id_card": {
        "keywords": ["id card", "identity card", "student id", "आईडी कार्ड", 
                    "ఐడి కార్డ్", "ஐடி கார்டு", "ಐಡಿ ಕಾರ್ಡ್"],
        "patterns": [r"id.*card", r"identity.*card", r"student.*id"]
    },
    "certificate": {
        "keywords": ["certificate", "bonafide", "transfer certificate", "प्रमाणपत्र", 
                    "सर्टिफिकेट", "సర్టిఫికేట్", "சான்றிதழ்", "ಪ್ರಮಾಣಪತ್ರ"],
        "patterns": [r"certificate", r"bonafide", r"transfer.*certificate"]
    },
    "canteen": {
        "keywords": ["canteen", "mess", "food", "कैंटीन", "मेस", "खाना", 
                    "కాంటీన్", "మెస్", "ఆహారం", "காந்தீன்", "மெஸ்", "ಉಣವು", "ಕ್ಯಾಂಟೀನ್", "ಮೆಸ್"],
        "patterns": [r"canteen", r"mess", r"canteen.*timing", r"food"]
    },
    "sports": {
        "keywords": ["sports", "gym", "playground", "खेल", "जिम", "क्रिकेट", 
                    "క్రీడలు", "జిమ్", "వ్యాయామం", "விளையாட்டு", "ஜிம்", "ಕ್ರೀಡೆ", "ಜಿಮ್"],
        "patterns": [r"sports", r"gym", r"playground", r"sports.*facility"]
    },
    "wifi": {
        "keywords": ["wifi", "internet", "network", "वाईफाई", "इंटरनेट", 
                    "వైఫై", "ఇంటర్నెట్", "వైఫై", "வைஃபை", "இணையம்", "ವೈಫೈ", "ಇಂಟರ್ನೆಟ್"],
        "patterns": [r"wifi", r"internet", r"network", r"wifi.*password"]
    },
    "transport": {
        "keywords": ["bus", "transport", "vehicle", "बस", "ट्रांसपोर्ट", 
                    "బస్", "రవాణా", "பஸ்", "போக்குவரத்து", "ಬಸ್", "ಸಾರಿಗೆ"],
        "patterns": [r"bus", r"transport", r"bus.*service", r"bus.*timing"]
    },
    "placement": {
        "keywords": ["placement", "job", "recruitment", "प्लेसमेंट", "नौकरी", 
                    "ప్లేస్మెంట్", "ఉద్యోగం", "வேலைவாய்ப்பு", "ಉದ್ಯೋಗ", "ಪ್ಲೇಸ್‌ಮೆಂಟ್"],
        "patterns": [r"placement", r"job", r"recruitment", r"campus.*placement"]
    },
    "internship": {
        "keywords": ["internship", "training", "intern", "इंटर्नशिप", "प्रशिक्षण", 
                    "ఇంటర్న్‌షిప్", "శిక్షణ", "பயிற்சி", "ಇಂಟರ್ನ್‌ಶಿಪ್", "ತರಬೇತಿ"],
        "patterns": [r"internship", r"training", r"summer.*internship"]
    },
    "workshop": {
        "keywords": ["workshop", "seminar", "वर्कशॉप", "सेमिनार", 
                    "వర్క్‌షాప్", "సెమినార్", "பட்டறை", "ಸೆಮಿನಾರ್", "ವರ್ಕ್‌ಷಾಪ್"],
        "patterns": [r"workshop", r"seminar", r"technical.*workshop"]
    },
    "lab": {
        "keywords": ["lab", "laboratory", "computer lab", "लैब", "प्रयोगशाला", 
                    "ల్యాబ్", "ప్రయోగశాల", "ஆய்வகம்", "ಪ್ರಯೋಗಶಾಲೆ", "ಲ್ಯಾಬ್"],
        "patterns": [r"lab", r"laboratory", r"computer.*lab", r"lab.*timing"]
    },
    "project": {
        "keywords": ["project", "final project", "mini project", "प्रोजेक्ट", 
                    "ప్రాజెక్ట్", "திட்டம்", "ಪ್ರಾಜೆಕ್ಟ್"],
        "patterns": [r"project", r"final.*project", r"project.*submission"]
    },
    "assignment": {
        "keywords": ["assignment", "homework", "असाइनमेंट", "होमवर्क", 
                    "అసైన్‌మెంట్", "హోంవర్క్", "பணி", "ವೀಟುಪಾಡಮ್", "ಅಸೈನ್‌ಮೆಂಟ್"],
        "patterns": [r"assignment", r"homework", r"assignment.*submission"]
    },
    "events": {
        "keywords": ["event", "festival", "fest", "कार्यक्रम", "उत्सव", 
                    "ఈవెంట్", "పండుగ", "நிகழ்வு", "ವಿಜಾ", "ಘಟನೆ", "ಹಬ್ಬ"],
        "patterns": [r"event", r"festival", r"tech.*fest", r"cultural.*fest"]
    },
    "fee_structure": {
        "keywords": ["fee structure", "total fee", "fee amount", "फीस स्ट्रक्चर", 
                    "कुल फीस", "ఫీజు నిర్మాణం", "మొత్తం ఫీజు", "கட்டண அமைப்பு", "ಶುಲ್ಕ ರಚನೆ"],
        "patterns": [r"fee.*structure", r"total.*fee", r"fee.*amount"]
    },
    "revaluation": {
        "keywords": ["revaluation", "recheck", "re-evaluation", "रीवैल्यूएशन", 
                    "रीचेक", "పునఃమూల్యాంకనం", "மறுமதிப்பீடு", "ಪುನರ್ಮೌಲ್ಯಮಾಪನ"],
        "patterns": [r"revaluation", r"recheck", r"re.*evaluation"]
    },
    "backlog": {
        "keywords": ["backlog", "atkt", "supply", "failed", "बैकलॉग", 
                    "ATKT", "सप्लाई", "బ్యాక్‌లాగ్", "பின்தங்கல்", "ಬ್ಯಾಕ್‌ಲಾಗ್"],
        "patterns": [r"backlog", r"atkt", r"supply.*exam", r"failed.*subject"]
    },
}


def classify_intent(text: str, language: str = "en") -> Tuple[str, float]:
    """
    Classify user intent from text.
    Returns: (intent_name, confidence_score)
    Confidence is between 0.0 and 1.0.
    """
    if not text or not text.strip():
        return "unknown", 0.0

    text_lower = text.lower().strip()
    
    # Fix common typos
    text_lower = text_lower.replace("feel", "fee").replace("fees", "fee")
    text_lower = text_lower.replace("hlo", "hello").replace("hii", "hi")
    text_lower = text_lower.replace("scholarship", "scholarship").replace("scholarship", "scholarship")
    
    intent_scores: Dict[str, float] = {}

    # Score each intent
    for intent, data in INTENT_PATTERNS.items():
        score = 0.0
        max_score = 0.0

        # Check keyword matches
        for keyword in data["keywords"]:
            keyword_lower = keyword.lower()
            if keyword_lower in text_lower:
                score += 2.0  # Full match
            # Removed aggressive partial match which caused false positives
            max_score += 2.0

        # Check pattern matches
        for pattern in data["patterns"]:
            if re.search(pattern, text_lower, re.IGNORECASE):
                score += 3.0  # Pattern match is strong
            max_score += 3.0

        # Normalize score
        if max_score > 0:
            intent_scores[intent] = min(score / max_score, 1.0)

    # If no matches, return unknown
    if not intent_scores or max(intent_scores.values()) == 0:
        return "unknown", 0.0

    # Return intent with highest score
    best_intent = max(intent_scores.items(), key=lambda x: x[1])
    return best_intent[0], best_intent[1]


def get_intent_confidence(text: str, intent: str) -> float:
    """Get confidence score for a specific intent."""
    _, confidence = classify_intent(text)
    return confidence

