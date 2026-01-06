import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings
from app.services.conversation_service import process_message
from app.models.models import User, Conversation

# Setup stub DB session
# Use the actual sqlite DB file
engine = create_engine(settings.SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

try:
    print("Simulating 'who are u' request...")
    user_id = 1
    # Ensure user exists or create one
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        user = User(language_preference="en", channel="web")
        db.add(user)
        db.commit()
        user_id = user.id
        print(f"Created temp user {user_id}")

    result = process_message(
        db,
        user_id,
        "who are u",
        language_preference="en"
    )
    print("Success!")
    print(result)
except Exception as e:
    print("CRASHED!")
    import traceback
    with open("traceback.txt", "w") as f:
        traceback.print_exc(file=f)
    print("Traceback written to traceback.txt")
finally:
    db.close()
