"""
Initialize database with tables and sample data.
Run this script to set up the database.
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.db.session import engine, Base
from app.db.init_db import seed_sample_data
from app.db.session import SessionLocal


def init_database():
    """Create all tables and seed sample data."""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("[OK] Tables created successfully!")

    print("\nSeeding sample data...")
    db = SessionLocal()
    try:
        seed_sample_data(db)
        print("[OK] Sample data seeded successfully!")
    except Exception as e:
        print(f"[ERROR] Error seeding data: {e}")
    finally:
        db.close()

    print("\n[SUCCESS] Database initialization complete!")
    print("\nYou can now start the server with: uvicorn app.main:app --reload")


if __name__ == "__main__":
    init_database()

