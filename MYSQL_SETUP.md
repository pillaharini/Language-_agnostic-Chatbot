# MySQL Setup Guide

## Step 1: Install MySQL Driver

The MySQL driver (`pymysql`) is already in `requirements.txt`. Install it:

```bash
pip install -r requirements.txt
```

## Step 2: Create MySQL Database

1. Open MySQL command line or MySQL Workbench
2. Create a new database:

```sql
CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Or using MySQL command line:
```bash
mysql -u root -p
CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

## Step 3: Configure .env File

1. Open the `.env` file in the project root
2. Update the MySQL connection string:

```env
SQLALCHEMY_DATABASE_URI=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/chatbot_db?charset=utf8mb4
```

**Replace:**
- `root` → Your MySQL username
- `YOUR_PASSWORD` → Your MySQL password
- `localhost` → Your MySQL host (if different)
- `3306` → Your MySQL port (if different)
- `chatbot_db` → Your database name

### Example:
```env
SQLALCHEMY_DATABASE_URI=mysql+pymysql://myuser:mypassword123@localhost:3306/chatbot_db?charset=utf8mb4
```

## Step 4: Initialize Database

Run the initialization script:

```bash
cd backend
python init_database.py
```

This will:
- Create all tables in your MySQL database
- Seed sample FAQ data

## Step 5: Start Server

```bash
uvicorn app.main:app --reload
```

## Troubleshooting

### Error: "Access denied for user"
- Check your MySQL username and password in `.env`
- Make sure the user has permissions to create databases/tables

### Error: "Unknown database 'chatbot_db'"
- Create the database first (Step 2)
- Check the database name in `.env` matches

### Error: "ModuleNotFoundError: No module named 'pymysql'"
- Install dependencies: `pip install -r requirements.txt`

### Connection Timeout
- Check MySQL is running: `mysql -u root -p`
- Verify host and port in `.env`
- Check firewall settings

## Testing Connection

Test your MySQL connection:

```python
import pymysql

try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='YOUR_PASSWORD',
        database='chatbot_db'
    )
    print("✓ MySQL connection successful!")
    connection.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Notes

- The `charset=utf8mb4` is important for supporting multilingual text (Hindi, Telugu, etc.)
- `pool_pre_ping=True` in session.py ensures connections are verified before use
- All tables will be created automatically when you run `init_database.py`

