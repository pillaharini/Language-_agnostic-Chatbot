"""
Script to create .env file for MySQL configuration
"""
env_content = """# Language Agnostic Campus Chatbot - Environment Variables
# MySQL Configuration

# Project
PROJECT_NAME=Language Agnostic Campus Chatbot
API_V1_STR=/api

# Security
SECRET_KEY=your-secret-key-change-this-in-production-2024
ACCESS_TOKEN_EXPIRE_MINUTES=480
ADMIN_JWT_ALGORITHM=HS256

# Database - MySQL Configuration
# Format: mysql+pymysql://username:password@host:port/database_name?charset=utf8mb4
# Replace YOUR_PASSWORD with your actual MySQL password
# Example: mysql+pymysql://root:mypassword123@localhost:3306/chatbot_db?charset=utf8mb4
SQLALCHEMY_DATABASE_URI=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/chatbot_db?charset=utf8mb4

# Instructions:
# 1. Create database in MySQL: CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
# 2. Replace 'root' with your MySQL username
# 3. Replace 'YOUR_PASSWORD' with your MySQL password
# 4. Replace 'localhost' if MySQL is on different host
# 5. Replace '3306' if MySQL uses different port
# 6. Replace 'chatbot_db' with your database name

# CORS (comma-separated origins, or * for all)
BACKEND_CORS_ORIGINS=*

# NLP / Training
INTENT_CONFIDENCE_THRESHOLD=0.6
MODEL_DIR=models
"""

if __name__ == "__main__":
    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)
    print(".env file created successfully!")
    print("\nNext steps:")
    print("1. Open .env file")
    print("2. Replace YOUR_PASSWORD with your MySQL password")
    print("3. Update username, host, port, database name if needed")
    print("4. Create database in MySQL: CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")

