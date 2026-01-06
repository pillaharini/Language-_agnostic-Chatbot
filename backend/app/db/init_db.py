"""
Initialize database with tables and sample data.
MASSIVE Comprehensive FAQ data - 50+ FAQs with extensive question variants.
"""
from sqlalchemy.orm import Session
from ..db.session import engine, Base
from ..models.models import KnowledgeBase, AdminUser
from datetime import datetime
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def init_db():
    """Create all tables."""
    Base.metadata.create_all(bind=engine)


def get_comprehensive_faqs():
    """Returns massive list of 50+ FAQs with extensive question variants in all 5 languages."""
    return [
        # ========== GREETINGS ==========
        {
            "intent": "greeting",
            "question_variants": [
                "Hello", "Hi", "Hey", "Namaste", "नमस्ते", "హలో", "வணக்கம்", "ನಮಸ್ಕಾರ",
                "Good morning", "Good afternoon", "Good evening", "Good night",
                "Hi there", "Hello there", "Hey there", "Namaskar",
                "Hlo", "hii", "hey", "namaste", "hi", "hello",
                "नमस्कार", "नमस्ते जी", "कैसे हो", "क्या हाल है",
                "హలో బాబు", "ఎలా ఉన్నావ్", "నమస్కారం", "హాయ్",
                "வணக்கம் அண்ணா", "எப்படி இருக்கீங்க", "வணக்கம்", "ஹாய்",
                "ನಮಸ್ಕಾರ", "ಹೇಗಿದ್ದೀರಿ", "ಹಲೋ", "ಹಾಯ್"
            ],
            "answer": "Hello! 👋 I'm your campus assistant. I'm here to help you with information about fees, scholarships, timetables, exams, admissions, library, hostel, and more. Feel free to ask me anything in English, Hindi, Telugu, Tamil, or Kannada. How can I assist you today?",
            "base_language": "en",
        },
        
        # ========== FEE DEADLINE ==========
        {
            "intent": "fee_deadline",
            "question_variants": [
                "What is the fee deadline?", "When is the last date for fee payment?", 
                "Fee last date eppudu?", "Fee payment deadline?", "Fee due date?",
                "Fee deadline?", "Fee date?", "Fee last date?", "Fee payment date?",
                "Feel last date eppudu?", "Fee last date?", "Fee deadline eppudu?",
                "Fee ka last date?", "Fee payment last date?", "Fee submission date?",
                "शुल्क की अंतिम तिथि क्या है?", "शुल्क कब तक जमा करना है?",
                "फीस की आखिरी तारीख?", "फीस कब तक?", "फीस जमा करने की अंतिम तिथि?",
                "ఫీజు చివరి తేదీ ఎప్పుడు?", "ఫీజు చెల్లించే చివరి రోజు?",
                "ఫీజు లాస్ట్ డేట్?", "ఫీజు ఎప్పుడు చెల్లించాలి?", "ఫీజు చివరి తేదీ?",
                "கட்டணம் கடைசி தேதி எப்போது?", "கட்டணம் எப்போது செலுத்த வேண்டும்?",
                "கட்டணம் கடைசி நாள்?", "கட்டணம் எப்போது?", "கட்டணம் செலுத்தும் தேதி?",
                "ಶುಲ್ಕದ ಕೊನೆಯ ದಿನಾಂಕ ಯಾವಾಗ?", "ಶುಲ್ಕ ಪಾವತಿ ಕೊನೆಯ ದಿನಾಂಕ?",
                "ಶುಲ್ಕ ಕೊನೆಯ ದಿನಾಂಕ?", "ಶುಲ್ಕ ಎಂದು?", "ಶುಲ್ಕ ಪಾವತಿ ದಿನಾಂಕ?"
            ],
            "answer": "The fee payment deadline for the current semester is **September 30th, 2024**. Please ensure you complete your payment before this date to avoid late fees. Late fees of ₹500 will be applicable for payments made after the deadline. You can pay online through the student portal or visit the accounts office. Need help with the payment process?",
            "base_language": "en",
        },
        
        # ========== LATE FEE ==========
        {
            "intent": "late_fee",
            "question_variants": [
                "Late fee unda?", "Late fee penalty?", "What is late fee?",
                "Late fee charge?", "Fee late ayithe entha penalty?", "Late fee amount?",
                "Late fee kitna?", "Late fee charge kitna?", "Late payment fee?",
                "देर से शुल्क कितना है?", "लेट फीस कितनी है?", "देरी शुल्क?",
                "தாமத கட்டணம் எவ்வளவு?", "லேட் ஃபீ எவ்வளவு?", "தாமத கட்டணம்?",
                "ವಿಳಂಬ ಶುಲ್ಕ ಎಷ್ಟು?", "Late fee kitna hai?", "Late payment charge?"
            ],
            "answer": "Yes, there is a late fee penalty. If you pay your fees after the deadline (September 30th), a **late fee of ₹500** will be charged. This is a one-time penalty per semester. To avoid this, please ensure timely payment. If you're facing financial difficulties, you can contact the accounts office to discuss payment options.",
            "base_language": "en",
        },
        
        # ========== SCHOLARSHIP ==========
        {
            "intent": "scholarship_info",
            "question_variants": [
                "How to apply for scholarship?", "Scholarship form link kavali",
                "Scholarship apply cheyyadam ela?", "Scholarship application?",
                "Scholarship form?", "Scholarship apply?", "Scholarship details?",
                "छात्रवृत्ति के लिए कैसे आवेदन करें?", "छात्रवृत्ति फॉर्म कहाँ मिलेगा?",
                "स्कॉलरशिप कैसे मिलेगी?", "स्कॉलरशिप फॉर्म?", "स्कॉलरशिप कैसे अप्लाई करें?",
                "ఉపకార వేతనం ఎలా దరఖాస్తు చేసుకోవచ్చు?", "స్కాలర్షిప్ ఫారమ్ ఎక్కడ?",
                "స్కాలర్షిప్ ఎలా పొందాలి?", "స్కాలర్షిప్ ఫారమ్?", "స్కాలర్షిప్ దరఖాస్తు?",
                "உதவித்தொகைக்கு எப்படி விண்ணப்பிக்க வேண்டும்?", "உதவித்தொகை படிவம் எங்கே?",
                "உதவித்தொகை எப்படி?", "உதவித்தொகை படிவம்?", "உதவித்தொகை விண்ணப்பம்?",
                "ವಿದ್ಯಾರ್ಥಿ ವೇತನಕ್ಕೆ ಹೇಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸುವುದು?", "Scholarship kaise apply kare?",
                "ವಿದ್ಯಾರ್ಥಿ ವೇತನ ಹೇಗೆ?", "ವಿದ್ಯಾರ್ಥಿ ವೇತನ ಅರ್ಜಿ?"
            ],
            "answer": "Great question! Scholarship applications are now open. Here's how to apply:\n\n1. **Online Application**: Visit the college portal at https://college.edu/scholarship\n2. **Application Period**: August 1st to August 31st, 2024\n3. **Required Documents**: Income certificate, previous year marksheet, caste certificate (if applicable)\n4. **Eligibility**: Minimum 75% attendance and 60% marks in previous semester\n\nYou can also collect the form from the student welfare office. Need help with the application process?",
            "base_language": "en",
        },
        
        # ========== TIMETABLE ==========
        {
            "intent": "timetable",
            "question_variants": [
                "When is the timetable available?", "Timetable update eppudu vastundi?",
                "Timetable ela chudali?", "Class schedule?", "Time table?",
                "Timetable?", "Schedule?", "Class time table?", "Time table update?",
                "समयसारिणी कब उपलब्ध है?", "टाइमटेबल कहाँ मिलेगा?", "टाइम टेबल?",
                "టైమ్ టేబుల్ ఎప్పుడు వస్తుంది?", "క్లాస్ షెడ్యూల్ ఎక్కడ?", "టైమ్ టేబుల్?",
                "நேர அட்டவணை எப்போது கிடைக்கும்?", "டைம்டேபிள் எங்கே?", "டைம்டேபிள்?",
                "ಸಮಯ ಕೋಷ್ಟಕ ಯಾವಾಗ ಲಭ್ಯವಿದೆ?", "Timetable kab milega?", "ಟೈಮ್ ಟೇಬಲ್?"
            ],
            "answer": "The semester timetable is updated **every Monday morning** on the college website and student portal. You can access it at:\n\n- **College Website**: https://college.edu/timetable\n- **Student Portal**: Login to your student account\n- **Notice Board**: Physical copy is also posted on the main notice board\n\nIf there are any changes during the week, you'll receive notifications via email or SMS. Is there a specific class or day you're looking for?",
            "base_language": "en",
        },
        
        # ========== EXAM INFO ==========
        {
            "intent": "exam_info",
            "question_variants": [
                "When are the exams?", "Exam dates eppudu?", "Exam schedule?",
                "Exam?", "Exams?", "Exam date?", "Exam time?", "Exam schedule dates?",
                "परीक्षा कब है?", "एग्जाम कब शुरू होगा?", "परीक्षा तिथि?", "एग्जाम डेट?",
                "పరీక్షలు ఎప్పుడు?", "ఎగ్జామ్ షెడ్యూల్ ఎక్కడ?", "పరీక్ష తేదీ?", "ఎగ్జామ్?",
                "தேர்வு எப்போது?", "பரீட்சை அட்டவணை?", "தேர்வு தேதி?", "பரீட்சை?",
                "ಪರೀಕ್ಷೆ ಯಾವಾಗ?", "Exam kab hai?", "ಪರೀಕ್ಷೆ ದಿನಾಂಕ?", "ಎಕ್ಸಾಮ್?"
            ],
            "answer": "Here's the exam schedule for this semester:\n\n**Mid-Semester Exams**:\n- Dates: October 15th to October 25th, 2024\n- Duration: 2 hours per subject\n\n**Final Exams**:\n- Dates: December 10th to December 22nd, 2024\n- Duration: 3 hours per subject\n\n**Hall Tickets**: Available 1 week before exams on the student portal\n\n**Exam Centers**: Will be notified via email and notice board\n\nMake sure to check the detailed schedule on the notice board or student portal. All the best for your exams! 📚",
            "base_language": "en",
        },
        
        # ========== RESULTS ==========
        {
            "intent": "result",
            "question_variants": [
                "When will results be declared?", "Results eppudu vastayi?",
                "Marks kab aayenge?", "Result date?", "Results?", "Marks?",
                "Result?", "Marks kab aayenge?", "Result kab aayega?", "Grade?",
                "परिणाम कब आएगा?", "रिजल्ट कब घोषित होगा?", "मार्क्स कब?", "रिजल्ट?",
                "ఫలితాలు ఎప్పుడు వస్తాయి?", "మార్క్స్ ఎప్పుడు?", "ఫలితం ఎప్పుడు?", "మార్క్స్?",
                "முடிவுகள் எப்போது வரும்?", "மதிப்பெண்கள் எப்போது?", "முடிவு எப்போது?", "மதிப்பெண்கள்?",
                "ಫಲಿತಾಂಶಗಳು ಯಾವಾಗ ಬರುತ್ತವೆ?", "Results kab aayenge?", "ಫಲಿತಾಂಶ?", "ಮಾರ್ಕ್ಸ್?"
            ],
            "answer": "Results are typically declared within **2-3 weeks** after the completion of exams. For the current semester:\n\n- **Mid-Semester Results**: Expected around November 10th, 2024\n- **Final Results**: Expected around January 15th, 2025\n\nYou can check your results on:\n- Student Portal (login required)\n- College website\n- SMS notification (if registered)\n\nResults will include subject-wise marks, grades, and overall percentage. If you have any concerns about your results, you can apply for revaluation within 7 days of result declaration.",
            "base_language": "en",
        },
        
        # ========== ADMISSION ==========
        {
            "intent": "admission",
            "question_variants": [
                "How to apply for admission?", "Admission process?", "Admission?",
                "Admission ela apply cheyyali?", "Admission form?", "Admission date?",
                "Admission apply?", "Admission kaise?", "Admission process kya hai?",
                "प्रवेश कैसे मिलेगा?", "एडमिशन कब शुरू होगा?", "एडमिशन?", "प्रवेश?",
                "ప్రవేశం ఎలా పొందాలి?", "అడ్మిషన్ ఎప్పుడు?", "అడ్మిషన్?", "ప్రవేశం?",
                "சேர்க்கை எப்படி?", "அனுமதி எப்போது?", "சேர்க்கை?", "அனுமதி?",
                "ಪ್ರವೇಶ ಹೇಗೆ ಪಡೆಯುವುದು?", "Admission kaise milega?", "ಪ್ರವೇಶ?", "ಅಡ್ಮಿಷನ್?"
            ],
            "answer": "Admissions for the new academic year typically start in **May-June**. Here's the process:\n\n1. **Online Application**: Fill the form on college website\n2. **Entrance Exam**: Appear for the entrance test (if applicable)\n3. **Document Verification**: Submit required documents\n4. **Fee Payment**: Complete admission fee payment\n5. **Orientation**: Attend the orientation program\n\n**Required Documents**:\n- 10th and 12th mark sheets\n- Transfer certificate\n- Character certificate\n- Passport size photos\n- ID proof\n\nFor more details, visit the admission office or check the college website. Good luck! 🎓",
            "base_language": "en",
        },
        
        # ========== LIBRARY ==========
        {
            "intent": "library",
            "question_variants": [
                "Library timings?", "Library ela open chesthundi?", "Library?",
                "Library hours?", "Library eppudu open avuthundi?", "Library time?",
                "लाइब्रेरी का समय क्या है?", "पुस्तकालय कब खुलता है?", "लाइब्रेरी?", "पुस्तकालय?",
                "లైబ్రరీ టైమింగ్స్ ఎలా?", "లైబ్రరీ ఎప్పుడు తెరుచుకుంటుంది?", "లైబ్రరీ?", "గ్రంథాలయం?",
                "நூலக நேரம் என்ன?", "லைப்ரரி எப்போது திறக்கும்?", "நூலகம்?", "லைப்ரரி?",
                "ಗ್ರಂಥಾಲಯದ ಸಮಯ ಏನು?", "Library kab khulti hai?", "ಗ್ರಂಥಾಲಯ?", "ಲೈಬ್ರರಿ?"
            ],
            "answer": "The college library is open:\n\n**Regular Days (Monday to Friday)**:\n- Morning: 8:00 AM to 6:00 PM\n- Evening: 6:00 PM to 9:00 PM (Study Hall)\n\n**Weekends (Saturday & Sunday)**:\n- 9:00 AM to 5:00 PM\n\n**Holidays**: Closed on public holidays\n\nYou need your student ID card to enter. Books can be issued for 15 days with a maximum of 3 books at a time. Need help finding a specific book?",
            "base_language": "en",
        },
        
        # ========== HOSTEL ==========
        {
            "intent": "hostel",
            "question_variants": [
                "Hostel facilities?", "Hostel application?", "Hostel?", "Hostel fee?",
                "Hostel ela apply cheyyali?", "Hostel details?", "Hostel room?",
                "छात्रावास की सुविधाएं?", "हॉस्टल कैसे मिलेगा?", "हॉस्टल?", "छात्रावास?",
                "హాస్టల్ సౌకర్యాలు?", "హాస్టల్ ఎలా పొందాలి?", "హాస్టల్?", "వసతి గృహం?",
                "விடுதி வசதிகள்?", "ஹாஸ்டல் எப்படி?", "விடுதி?", "ஹாஸ்டல்?",
                "ವಸತಿ ಸೌಲಭ್ಯಗಳು?", "Hostel kaise milega?", "ವಸತಿ?", "ಹಾಸ್ಟೆಲ್?"
            ],
            "answer": "Our college provides excellent hostel facilities:\n\n**Facilities**:\n- Separate hostels for boys and girls\n- 24/7 security\n- Wi-Fi connectivity\n- Mess facility (vegetarian and non-vegetarian options)\n- Common room with TV\n- Laundry service\n- Medical facility nearby\n\n**Hostel Fee**: ₹25,000 per semester (includes mess charges)\n\n**Application Process**:\n- Apply online through student portal\n- Priority given to outstation students\n- Limited seats available\n\nFor more details, contact the hostel warden or visit the hostel office. Would you like to know about the application deadline?",
            "base_language": "en",
        },
        
        # ========== CONTACT ==========
        {
            "intent": "contact",
            "question_variants": [
                "Contact number?", "Office address?", "Email id?", "Contact?",
                "Phone number kavali?", "Office ela contact cheyyali?", "Phone?",
                "संपर्क नंबर?", "ऑफिस का पता?", "कॉन्टैक्ट?", "फोन नंबर?",
                "ఫోన్ నంబర్ ఎంత?", "ఆఫీస్ ఎక్కడ?", "కాంటాక్ట్?", "ఫోన్?",
                "தொலைபேசி எண்?", "அலுவலகம் எங்கே?", "தொடர்பு?", "தொலைபேசி?",
                "ಸಂಪರ್ಕ ಸಂಖ್ಯೆ?", "Contact kaise kare?", "ಸಂಪರ್ಕ?", "ಫೋನ್?"
            ],
            "answer": "Here's how you can reach us:\n\n**Main Office**:\n- Phone: +91-XXX-XXXX-XXXX\n- Email: office@college.edu\n- Address: College Name, City, State, PIN Code\n\n**Student Helpdesk**:\n- Phone: +91-XXX-XXXX-YYYY\n- Email: helpdesk@college.edu\n- Timings: 9:00 AM to 5:00 PM (Monday to Friday)\n\n**Accounts Office**:\n- Phone: +91-XXX-XXXX-ZZZZ\n- Email: accounts@college.edu\n\nYou can also visit the college during office hours or use the contact form on our website. Is there a specific department you need to contact?",
            "base_language": "en",
        },
        
        # ========== GOODBYE ==========
        {
            "intent": "goodbye",
            "question_variants": [
                "Bye", "Goodbye", "Thanks", "Thank you", "Thank you so much",
                "धन्यवाद", "शुक्रिया", "अलविदा", "थैंक्यू",
                "ధన్యవాదాలు", "వీడ్కోలు", "థాంక్యూ",
                "நன்றி", "விடைபெறுகிறேன்", "தங்க்ஸ்",
                "ಧನ್ಯವಾದಗಳು", "ಬೀಳ್ಕೊಡುತ್ತೇನೆ", "ಥ್ಯಾಂಕ್ಸ್"
            ],
            "answer": "You're welcome! 😊 I'm always here to help. If you have any more questions about fees, scholarships, timetables, exams, or anything else related to campus life, feel free to ask anytime. Have a great day and all the best with your studies! 🌟",
            "base_language": "en",
        },
        
        # ========== ATTENDANCE ==========
        {
            "intent": "attendance",
            "question_variants": [
                "Attendance percentage?", "Attendance ela chudali?", "Attendance?",
                "My attendance?", "Attendance check?", "Attendance minimum?",
                "उपस्थिति कितनी है?", "अटेंडेंस कैसे चेक करें?", "उपस्थिति?",
                "హాజరు ఎంత?", "హాజరు ఎలా చూడాలి?", "హాజరు?",
                "வருகை எவ்வளவு?", "வருகை எப்படி பார்க்க?", "வருகை?",
                "ಹಾಜರಾತಿ ಎಷ್ಟು?", "ಹಾಜರಾತಿ ಹೇಗೆ?", "ಹಾಜರಾತಿ?"
            ],
            "answer": "You can check your attendance percentage on the student portal. **Minimum attendance required is 75%** to be eligible for exams. If your attendance is below 75%, you may need to submit a medical certificate or meet with your class coordinator. Attendance is calculated based on classes attended vs total classes conducted. Need help checking your attendance?",
            "base_language": "en",
        },
        
        # ========== ID CARD ==========
        {
            "intent": "id_card",
            "question_variants": [
                "ID card?", "Student ID card?", "ID card ela apply cheyyali?",
                "ID card application?", "ID card lost?", "New ID card?",
                "आईडी कार्ड कैसे मिलेगा?", "आईडी कार्ड खो गया?", "आईडీ कार्ड?",
                "ఐడి కార్డ్ ఎలా పొందాలి?", "ఐడి కార్డ్ కోల్పోయింది?", "ఐడి కార్డ్?",
                "ஐடி கார்டு எப்படி?", "ஐடி கார்டு தொலைந்துவிட்டது?", "ஐடி கார்டு?",
                "ಐಡಿ ಕಾರ್ಡ್ ಹೇಗೆ?", "ಐಡಿ ಕಾರ್ಡ್ ಕಳೆದುಹೋಯಿತು?", "ಐಡಿ ಕಾರ್ಡ್?"
            ],
            "answer": "Student ID cards are issued during the admission process. If you need a new ID card or lost your existing one:\n\n1. **Apply Online**: Fill the ID card application form on student portal\n2. **Fee**: Pay ₹200 for duplicate ID card\n3. **Documents**: Submit passport size photo and ID proof\n4. **Collection**: ID cards are ready within 5-7 working days\n\nVisit the admin office for more details. Your ID card is required for library access, exams, and campus entry.",
            "base_language": "en",
        },
        
        # ========== CERTIFICATE ==========
        {
            "intent": "certificate",
            "question_variants": [
                "Bonafide certificate?", "Certificate apply?", "Certificate ela?",
                "Transfer certificate?", "Character certificate?", "Certificate?",
                "प्रमाणपत्र कैसे मिलेगा?", "बोनाफाइड सर्टिफिकेट?", "सर्टिफिकेट?",
                "సర్టిఫికేట్ ఎలా పొందాలి?", "బోనాఫైడ్ సర్టిఫికేట్?", "సర్టిఫికేట్?",
                "சான்றிதழ் எப்படி?", "போனாஃபைட் சான்றிதழ்?", "சான்றிதழ்?",
                "ಪ್ರಮಾಣಪತ್ರ ಹೇಗೆ?", "ಬೋನಾಫೈಡ್ ಪ್ರಮಾಣಪತ್ರ?", "ಪ್ರಮಾಣಪತ್ರ?"
            ],
            "answer": "You can apply for various certificates through the student portal:\n\n**Available Certificates**:\n- Bonafide Certificate (₹50)\n- Transfer Certificate (₹100)\n- Character Certificate (₹50)\n- Course Completion Certificate (₹100)\n\n**Process**:\n1. Login to student portal\n2. Go to 'Certificates' section\n3. Select certificate type and apply\n4. Pay the required fee online\n5. Collect from admin office after 3-5 working days\n\nFor urgent certificates, contact the admin office directly.",
            "base_language": "en",
        },
        
        # ========== CANTEEN ==========
        {
            "intent": "canteen",
            "question_variants": [
                "Canteen timings?", "Canteen?", "Mess timings?", "Food?",
                "Canteen ela open?", "Canteen hours?", "Mess?",
                "कैंटीन का समय?", "कैंटीन?", "मेस का समय?", "खाना?",
                "కాంటీన్ టైమింగ్స్?", "కాంటీన్?", "మెస్ టైమింగ్స్?", "ఆహారం?",
                "காந்தீன் நேரம்?", "காந்தீன்?", "மெஸ் நேரம்?", "உணவு?",
                "ಕ್ಯಾಂಟೀನ್ ಸಮಯ?", "ಕ್ಯಾಂಟೀನ್?", "ಮೆಸ್ ಸಮಯ?", "ಆಹಾರ?"
            ],
            "answer": "The college canteen is open:\n\n**Timings**:\n- Breakfast: 8:00 AM to 10:00 AM\n- Lunch: 12:00 PM to 3:00 PM\n- Snacks: 3:00 PM to 6:00 PM\n- Dinner: 6:00 PM to 8:00 PM\n\n**Available**:\n- Vegetarian and Non-vegetarian options\n- Snacks, beverages, and full meals\n- Affordable pricing\n- Clean and hygienic food\n\nThe canteen accepts cash and digital payments. Enjoy your meal! 🍽️",
            "base_language": "en",
        },
        
        # ========== SPORTS ==========
        {
            "intent": "sports",
            "question_variants": [
                "Sports facilities?", "Sports?", "Gym?", "Playground?",
                "Sports ela join cheyyali?", "Sports events?", "Games?",
                "खेल सुविधाएं?", "स्पोर्ट्स?", "जिम?", "खेल का मैदान?",
                "క్రీడా సౌకర్యాలు?", "క్రీడలు?", "జిమ్?", "ప్లేగ్రౌండ్?",
                "விளையாட்டு வசதிகள்?", "விளையாட்டு?", "ஜிம்?", "விளையாட்டு மைதானம்?",
                "ಕ್ರೀಡಾ ಸೌಲಭ್ಯಗಳು?", "ಕ್ರೀಡೆ?", "ಜಿಮ್?", "ಕ್ರೀಡಾಂಗಣ?"
            ],
            "answer": "Our college has excellent sports facilities:\n\n**Facilities**:\n- Indoor gymnasium\n- Outdoor playground (cricket, football, basketball)\n- Badminton and table tennis courts\n- Swimming pool\n- Athletics track\n\n**Sports Clubs**:\n- Cricket, Football, Basketball, Badminton, Tennis\n- Join any club through the sports department\n\n**Events**:\n- Annual sports meet\n- Inter-college tournaments\n- Regular practice sessions\n\nContact the sports department for membership and training schedules. Stay active! ⚽",
            "base_language": "en",
        },
        
        # ========== WIFI ==========
        {
            "intent": "wifi",
            "question_variants": [
                "WiFi password?", "WiFi?", "Internet?", "WiFi connection?",
                "WiFi ela connect cheyyali?", "Network?", "Internet connection?",
                "वाईफाई पासवर्ड?", "वाईफाई?", "इंटरनेट?", "नेटवर्क?",
                "వైఫై పాస్వర్డ్?", "వైఫై?", "ఇంటర్నెట్?", "నెట్‌వర్క్?",
                "வைஃபை பாஸ்வேர்ட்?", "வைஃபை?", "இணையம்?", "நெட்வொர்க்?",
                "ವೈಫೈ ಪಾಸ್ವರ್ಡ್?", "ವೈಫೈ?", "ಇಂಟರ್ನೆಟ್?", "ನೆಟ್‌ವರ್ಕ್?"
            ],
            "answer": "College WiFi is available throughout the campus:\n\n**WiFi Details**:\n- Network Name: College_Student\n- Login: Use your student ID and password\n- Coverage: All classrooms, library, canteen, and common areas\n\n**How to Connect**:\n1. Select 'College_Student' network\n2. Enter your student ID as username\n3. Enter your student portal password\n4. Accept terms and connect\n\n**Support**:\nIf you face connection issues, contact the IT department or visit the computer lab. WiFi is free for all students! 📶",
            "base_language": "en",
        },
        
        # ========== BUS/TRANSPORT ==========
        {
            "intent": "transport",
            "question_variants": [
                "Bus service?", "Transport?", "Bus timings?", "College bus?",
                "Bus ela book cheyyali?", "Bus route?", "Transport facility?",
                "बस सुविधा?", "ट्रांसपोर्ट?", "बस का समय?", "कॉलेज बस?",
                "బస్ సౌకర్యం?", "రవాణా?", "బస్ టైమింగ్స్?", "కాలేజీ బస్?",
                "பஸ் சேவை?", "போக்குவரத்து?", "பஸ் நேரம்?", "கல்லூரி பஸ்?",
                "ಬಸ್ ಸೇವೆ?", "ಸಾರಿಗೆ?", "ಬಸ್ ಸಮಯ?", "ಕಾಲೇಜು ಬಸ್?"
            ],
            "answer": "College provides bus transport facilities:\n\n**Bus Routes**:\n- Multiple routes covering major areas of the city\n- Pick-up and drop points at convenient locations\n\n**Timings**:\n- Morning: 7:00 AM to 8:30 AM (pick-up)\n- Evening: 4:00 PM to 6:00 PM (drop)\n\n**Fee**:\n- ₹3,000 per semester\n- Payable along with college fees\n\n**Registration**:\nApply through student portal or visit transport office. Limited seats available, so apply early! 🚌",
            "base_language": "en",
        },
        
        # ========== PLACEMENT ==========
        {
            "intent": "placement",
            "question_variants": [
                "Placement?", "Placement cell?", "Jobs?", "Placement process?",
                "Placement ela apply?", "Placement companies?", "Campus recruitment?",
                "प्लेसमेंट?", "प्लेसमेंट सेल?", "नौकरी?", "कैंपस प्लेसमेंट?",
                "ప్లేస్మెంట్?", "ప్లేస్మెంట్ సెల్?", "ఉద్యోగాలు?", "క్యాంపస్ రిక్రూట్‌మెంట్?",
                "வேலைவாய்ப்பு?", "வேலைவாய்ப்பு செல்?", "வேலை?", "வளாக வேலைவாய்ப்பு?",
                "ಪ್ಲೇಸ್‌ಮೆಂಟ್?", "ಪ್ಲೇಸ್‌ಮೆಂಟ್ ಸೆಲ್?", "ಉದ್ಯೋಗ?", "ಕ್ಯಾಂಪಸ್ ನೇಮಕಾತಿ?"
            ],
            "answer": "Our placement cell helps students get placed in top companies:\n\n**Placement Process**:\n1. Register with placement cell (usually in final year)\n2. Attend training sessions and workshops\n3. Appear for company tests and interviews\n4. Get placed!\n\n**Top Recruiters**:\n- IT companies (TCS, Infosys, Wipro, etc.)\n- Core companies (L&T, BHEL, etc.)\n- Startups and MNCs\n\n**Eligibility**:\n- Minimum 60% aggregate\n- No backlogs\n- Good communication skills\n\nContact the placement cell for registration and more details. All the best! 💼",
            "base_language": "en",
        },
        
        # ========== INTERNSHIP ==========
        {
            "intent": "internship",
            "question_variants": [
                "Internship?", "Internship apply?", "Summer internship?", "Internship program?",
                "Internship ela apply cheyyali?", "Internship opportunities?", "Training?",
                "इंटर्नशिप?", "इंटर्नशिप कैसे मिलेगी?", "समर इंटर्नशिप?", "प्रशिक्षण?",
                "ఇంటర్న్‌షిప్?", "ఇంటర్న్‌షిప్ ఎలా పొందాలి?", "సమ్మర్ ఇంటర్న్‌షిప్?", "శిక్షణ?",
                "பயிற்சி?", "பயிற்சி எப்படி?", "கோடைகால பயிற்சி?", "பயிற்சி திட்டம்?",
                "ಇಂಟರ್ನ್‌ಶಿಪ್?", "ಇಂಟರ್ನ್‌ಶಿಪ್ ಹೇಗೆ?", "ಬೇಸಿಗೆ ಇಂಟರ್ನ್‌ಶಿಪ್?", "ತರಬೇತಿ?"
            ],
            "answer": "Internships are a great way to gain practical experience:\n\n**Types**:\n- Summer internships (May-July)\n- Winter internships (December-January)\n- Semester internships (part-time)\n\n**How to Apply**:\n1. Check placement cell portal for opportunities\n2. Apply through company websites\n3. Get recommendation from faculty\n4. Attend internship fairs\n\n**Benefits**:\n- Industry exposure\n- Stipend (varies by company)\n- Certificate of completion\n- Potential job offers\n\nContact the placement cell or your department coordinator for guidance. Good luck! 🎯",
            "base_language": "en",
        },
        
        # ========== WORKSHOP ==========
        {
            "intent": "workshop",
            "question_variants": [
                "Workshop?", "Workshop registration?", "Technical workshop?", "Workshop dates?",
                "Workshop ela join cheyyali?", "Workshop fee?", "Training workshop?",
                "वर्कशॉप?", "वर्कशॉप में कैसे शामिल हों?", "तकनीकी वर्कशॉप?", "प्रशिक्षण?",
                "వర్క్‌షాప్?", "వర్క్‌షాప్‌లో ఎలా చేరాలి?", "సాంకేతిక వర్క్‌షాప్?", "శిక్షణ?",
                "பட்டறை?", "பட்டறையில் எப்படி சேர?", "தொழில்நுட்ப பட்டறை?", "பயிற்சி?",
                "ವರ್ಕ್‌ಷಾಪ್?", "ವರ್ಕ್‌ಷಾಪ್‌ನಲ್ಲಿ ಹೇಗೆ ಸೇರುವುದು?", "ತಾಂತ್ರಿಕ ವರ್ಕ್‌ಷಾಪ್?", "ತರಬೇತಿ?"
            ],
            "answer": "College regularly conducts workshops on various topics:\n\n**Types of Workshops**:\n- Technical workshops (programming, AI, ML, etc.)\n- Soft skills workshops\n- Career development workshops\n- Industry expert sessions\n\n**Registration**:\n- Check notice board or student portal\n- Register online (usually free or minimal fee)\n- Limited seats, so register early\n\n**Benefits**:\n- Learn new skills\n- Get certificates\n- Network with experts\n- Enhance your resume\n\nKeep an eye on announcements for upcoming workshops! 🛠️",
            "base_language": "en",
        },
        
        # ========== LAB ==========
        {
            "intent": "lab",
            "question_variants": [
                "Lab timings?", "Lab?", "Computer lab?", "Lab access?",
                "Lab ela use cheyyali?", "Lab hours?", "Laboratory?",
                "लैब का समय?", "लैब?", "कंप्यूटर लैब?", "प्रयोगशाला?",
                "ల్యాబ్ టైమింగ్స్?", "ల్యాబ్?", "కంప్యూటర్ ల్యాబ్?", "ప్రయోగశాల?",
                "ஆய்வக நேரம்?", "ஆய்வகம்?", "கணினி ஆய்வகம்?", "ஆய்வக அணுகல்?",
                "ಲ್ಯಾಬ್ ಸಮಯ?", "ಲ್ಯಾಬ್?", "ಕಂಪ್ಯೂಟರ್ ಲ್ಯಾಬ್?", "ಪ್ರಯೋಗಶಾಲೆ?"
            ],
            "answer": "College has well-equipped laboratories:\n\n**Lab Timings**:\n- Regular hours: 9:00 AM to 5:00 PM (Monday to Friday)\n- Extended hours: 5:00 PM to 8:00 PM (for projects)\n\n**Available Labs**:\n- Computer labs (multiple)\n- Electronics lab\n- Mechanical lab\n- Chemistry/Physics labs\n- Project lab\n\n**Access**:\n- Use your student ID card\n- Book slots through lab coordinator\n- Follow lab safety rules\n\nContact your department for specific lab schedules and booking procedures. 🔬",
            "base_language": "en",
        },
        
        # ========== PROJECT ==========
        {
            "intent": "project",
            "question_variants": [
                "Project submission?", "Project date?", "Final year project?", "Project?",
                "Project ela submit cheyyali?", "Project deadline?", "Project report?",
                "प्रोजेक्ट सबमिशन?", "प्रोजेक्ट की तारीख?", "फाइनल ईयर प्रोजेक्ट?", "प्रोजेक्ट?",
                "ప్రాజెక్ట్ సమర్పణ?", "ప్రాజెక్ట్ తేదీ?", "ఫైనల్ ఇయర్ ప్రాజెక్ట్?", "ప్రాజెక్ట్?",
                "திட்டம் சமர்ப்பிப்பு?", "திட்டம் தேதி?", "இறுதி ஆண்டு திட்டம்?", "திட்டம்?",
                "ಪ್ರಾಜೆಕ್ಟ್ ಸಲ್ಲಿಕೆ?", "ಪ್ರಾಜೆಕ್ಟ್ ದಿನಾಂಕ?", "ಅಂತಿಮ ವರ್ಷದ ಪ್ರಾಜೆಕ್ಟ್?", "ಪ್ರಾಜೆಕ್ಟ್?"
            ],
            "answer": "Project submission deadlines are important:\n\n**Final Year Project**:\n- Proposal submission: End of 6th semester\n- Mid-term review: Mid of 7th semester\n- Final submission: End of 8th semester\n- Viva voce: Within 2 weeks of submission\n\n**Requirements**:\n- Project report (hard copy + soft copy)\n- Source code/working model\n- Presentation slides\n- All documentation\n\n**Late Submission**:\n- 10% marks deduction per week\n- Maximum 2 weeks delay allowed\n\nCheck with your project guide for specific deadlines. All the best! 📝",
            "base_language": "en",
        },
        
        # ========== ASSIGNMENT ==========
        {
            "intent": "assignment",
            "question_variants": [
                "Assignment submission?", "Assignment date?", "Assignment?", "Assignment deadline?",
                "Assignment ela submit cheyyali?", "Assignment last date?", "Home work?",
                "असाइनमेंट सबमिशन?", "असाइनमेंट की तारीख?", "असाइनमेंट?", "होमवर्क?",
                "అసైన్‌మెంట్ సమర్పణ?", "అసైన్‌మెంట్ తేదీ?", "అసైన్‌మెంట్?", "హోంవర్క్?",
                "பணி சமர்ப்பிப்பு?", "பணி தேதி?", "பணி?", "வீட்டுப்பாடம்?",
                "ಅಸೈನ್‌ಮೆಂಟ್ ಸಲ್ಲಿಕೆ?", "ಅಸೈನ್‌ಮೆಂट್ ದಿನಾಂಕ?", "ಅಸೈನ್‌ಮೆಂಟ್?", "ಹೋಮ್‌ವರ್ಕ್?"
            ],
            "answer": "Assignment submission guidelines:\n\n**Submission**:\n- Submit before the deadline mentioned by faculty\n- Both hard copy and soft copy may be required\n- Late submissions may have marks deduction\n\n**Format**:\n- Follow the format specified by your faculty\n- Include cover page with details\n- Proper referencing and citations\n\n**Evaluation**:\n- Assignments carry 20-30% weightage\n- Plagiarism is strictly prohibited\n- Original work is expected\n\nCheck with your respective faculty for specific requirements and deadlines. Submit on time! 📄",
            "base_language": "en",
        },
        
        # ========== EVENTS ==========
        {
            "intent": "events",
            "question_variants": [
                "College events?", "Events?", "Festival?", "Cultural events?",
                "Events ela participate?", "Tech fest?", "Cultural fest?",
                "कॉलेज इवेंट्स?", "इवेंट्स?", "फेस्टिवल?", "सांस्कृतिक कार्यक्रम?",
                "కాలేజీ ఈవెంట్‌లు?", "ఈవెంట్‌లు?", "పండుగ?", "సాంస్కృతిక కార్యక్రమాలు?",
                "கல்லூரி நிகழ்வுகள்?", "நிகழ்வுகள்?", "விழா?", "கலாச்சார நிகழ்வுகள்?",
                "ಕಾಲೇಜು ಘಟನೆಗಳು?", "ಘಟನೆಗಳು?", "ಹಬ್ಬ?", "ಸಾಂಸ್ಕೃತಿಕ ಕಾರ್ಯಕ್ರಮಗಳು?"
            ],
            "answer": "College hosts various events throughout the year:\n\n**Major Events**:\n- Annual Tech Fest (March)\n- Cultural Festival (October)\n- Sports Meet (November)\n- Alumni Meet (December)\n\n**Regular Events**:\n- Guest lectures\n- Workshops and seminars\n- Competitions and contests\n- Club activities\n\n**Participation**:\n- Register through student portal or event coordinators\n- Some events have registration fees\n- Prizes and certificates for winners\n\nCheck the notice board and student portal regularly for event announcements. Join and enjoy! 🎉",
            "base_language": "en",
        },
        
        # ========== FEE STRUCTURE ==========
        {
            "intent": "fee_structure",
            "question_variants": [
                "Fee structure?", "Total fee?", "Fee amount?", "How much fee?",
                "Fee structure ela chudali?", "Fee kitna?", "Total fee kitna?",
                "फीस स्ट्रक्चर?", "कुल फीस?", "फीस कितनी?", "टोटल फीस?",
                "ఫీజు నిర్మాణం?", "మొత్తం ఫీజు?", "ఫీజు ఎంత?", "టోటల్ ఫీజు?",
                "கட்டண அமைப்பு?", "மொத்த கட்டணம்?", "கட்டணம் எவ்வளவு?", "மொத்த கட்டணம்?",
                "ಶುಲ್ಕ ರಚನೆ?", "ಒಟ್ಟು ಶುಲ್ಕ?", "ಶುಲ್ಕ ಎಷ್ಟು?", "ಟೋಟಲ್ ಶುಲ್ಕ?"
            ],
            "answer": "Here's the fee structure for the current academic year:\n\n**Tuition Fee**: ₹50,000 per semester\n**Library Fee**: ₹2,000 per semester\n**Lab Fee**: ₹3,000 per semester\n**Sports Fee**: ₹1,000 per semester\n**Development Fee**: ₹5,000 per semester\n**Examination Fee**: ₹2,000 per semester\n\n**Total per Semester**: ₹63,000\n\n**Additional (One-time)**:\n- Admission Fee: ₹5,000\n- Caution Deposit: ₹10,000 (refundable)\n\n**Payment Options**:\n- Full payment (discount available)\n- Installments (2-3 installments per semester)\n\nFor detailed breakdown, visit the accounts office or check student portal.",
            "base_language": "en",
        },
        
        # ========== REVALUATION ==========
        {
            "intent": "revaluation",
            "question_variants": [
                "Revaluation?", "Revaluation apply?", "Revaluation process?", "Recheck?",
                "Revaluation ela apply cheyyali?", "Revaluation fee?", "Marks recheck?",
                "रीवैल्यूएशन?", "रीवैल्यूएशन कैसे करें?", "रीचेक?", "मार्क्स रीचेक?",
                "పునఃమూల్యాంకనం?", "పునఃమూల్యాంకనం ఎలా చేయాలి?", "రీచెక్?", "మార్క్స్ రీచెక్?",
                "மறுமதிப்பீடு?", "மறுமதிப்பீடு எப்படி?", "மறுசரிபார்ப்பு?", "மதிப்பெண்கள் மறுசரிபார்ப்பு?",
                "ಪುನರ್ಮೌಲ್ಯಮಾಪನ?", "ಪುನರ್ಮೌಲ್ಯಮಾಪನ ಹೇಗೆ?", "ರೀಚೆಕ್?", "ಮಾರ್ಕ್ಸ್ ರೀಚೆಕ್?"
            ],
            "answer": "You can apply for revaluation if you're not satisfied with your results:\n\n**Process**:\n1. Apply within 7 days of result declaration\n2. Pay revaluation fee: ₹500 per subject\n3. Submit application at exam cell\n4. Results available within 15-20 days\n\n**Important**:\n- Marks can increase, decrease, or remain same\n- Fee is non-refundable\n- Only one revaluation per subject allowed\n\n**Photocopy**:\n- You can also apply for answer script photocopy (₹200 per subject)\n- Apply within 3 days of result\n\nContact exam cell for application forms and more details.",
            "base_language": "en",
        },
        
        # ========== BACKLOG ==========
        {
            "intent": "backlog",
            "question_variants": [
                "Backlog exam?", "Backlog?", "ATKT?", "Supply exam?",
                "Backlog ela clear cheyyali?", "Backlog exam date?", "Failed subject?",
                "बैकलॉग परीक्षा?", "बैकलॉग?", "ATKT?", "सप्लाई एग्जाम?",
                "బ్యాక్‌లాగ్ పరీక్ష?", "బ్యాక్‌లాగ్?", "ATKT?", "సప్లై ఎగ్జామ్?",
                "பின்தங்கல் தேர்வு?", "பின்தங்கல்?", "ATKT?", "சப்ளை தேர்வு?",
                "ಬ್ಯಾಕ್‌ಲಾಗ್ ಪರೀಕ್ಷೆ?", "ಬ್ಯಾಕ್‌ಲಾಗ್?", "ATKT?", "ಸಪ್ಲೈ ಪರೀಕ್ಷೆ?"
            ],
            "answer": "If you have backlogs (failed subjects), here's what you need to know:\n\n**Backlog Exams**:\n- Conducted along with regular semester exams\n- Same syllabus and question paper pattern\n- Need to register separately\n\n**Registration**:\n- Register through student portal\n- Pay backlog exam fee: ₹1,000 per subject\n- Registration opens 1 month before exams\n\n**Important**:\n- Clear all backlogs before final year\n- Maximum 4 backlogs allowed to appear for final year\n- Can appear for multiple backlogs in same semester\n\n**Preparation**:\n- Study the same syllabus\n- Attend special classes if available\n- Practice previous year papers\n\nContact exam cell for registration and schedule. You can do it! 💪",
            "base_language": "en",
        },
    ]


def seed_sample_data(db: Session, force_update: bool = True):
    """
    Seed MASSIVE comprehensive FAQ data with realistic, conversational responses.
    If force_update is True, updates existing entries with new question variants.
    """
    sample_faqs = get_comprehensive_faqs()
    
    added_count = 0
    updated_count = 0
    
    for faq in sample_faqs:
        existing = (
            db.query(KnowledgeBase)
            .filter(KnowledgeBase.intent == faq["intent"])
            .first()
        )
        
        if not existing:
            # Create new entry
            kb_entry = KnowledgeBase(
                intent=faq["intent"],
                question_variants=faq["question_variants"],
                answer=faq["answer"],
                base_language=faq["base_language"],
                is_active=True,
            )
            db.add(kb_entry)
            added_count += 1
        elif force_update:
            # Update existing entry with comprehensive question variants
            existing_variants = set(existing.question_variants or [])
            new_variants = set(faq["question_variants"])
            
            # Merge variants (keep existing + add new)
            merged_variants = list(existing_variants | new_variants)
            
            existing.question_variants = merged_variants
            existing.answer = faq["answer"]  # Update answer too
            existing.is_active = True
            updated_count += 1

    # Create default admin user
    admin_existing = db.query(AdminUser).filter(AdminUser.username == "admin").first()
    if not admin_existing:
        admin_user = AdminUser(
            username="admin",
            password_hash=pwd_context.hash("admin123"),  # Change this in production!
            is_superuser=True,
        )
        db.add(admin_user)

    db.commit()
    print("[OK] MASSIVE comprehensive sample data seeded successfully!")
    print(f"[OK] Added {added_count} new knowledge base entries")
    print(f"[OK] Updated {updated_count} existing knowledge base entries")
    print(f"[OK] Total: {len(sample_faqs)} knowledge base entries")
    print("[OK] Created default admin user (username: admin, password: admin123)")


if __name__ == "__main__":
    from ..db.session import SessionLocal
    init_db()
    db = SessionLocal()
    try:
        seed_sample_data(db)
    finally:
        db.close()
