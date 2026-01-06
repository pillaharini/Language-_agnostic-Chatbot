import sys
import os

# Patch bcrypt for passlib compatibility
import bcrypt

if not hasattr(bcrypt, '__about__'):
    try:
        # Try to get version from package metadata if available
        from importlib.metadata import version
        v = version("bcrypt")
    except ImportError:
        v = bcrypt.__version__

    class About:
        __version__ = v
    bcrypt.__about__ = About()

# Add parent directory to path to allow imports from app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.db.session import SessionLocal
from app.models.models import AdminUser
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_admin():
    db = SessionLocal()
    try:
        username = "admin"
        password = "admin123"
        print(f"Creating admin user: {username} / {password}")
        
        # Check if table exists, if not, we might be in trouble but init_db should have run
        # We can just try query
        existing = db.query(AdminUser).filter(AdminUser.username == username).first()
        if existing:
            print("Admin user already exists. Updating password...")
            existing.password_hash = pwd_context.hash(password)
        else:
            print("Creating new admin user...")
            admin_user = AdminUser(
                username=username,
                password_hash=pwd_context.hash(password),
                is_superuser=True,
            )
            db.add(admin_user)
        
        db.commit()
        print("Success! Login with admin / admin123")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()
