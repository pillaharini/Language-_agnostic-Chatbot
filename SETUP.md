# Setup Guide - Language Agnostic Campus Chatbot

## Quick Start (5 Minutes)

### Step 1: Install Python Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Initialize Database

Open MySQL and run:
```sql
CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
Update .env File


```bash
cd backend
python init_database.py
```

This will:
- Create all database tables
- Seed sample FAQ data (fee deadlines, scholarships, timetables, etc.)

### Step 3: Start Backend Server

```bash
# From backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or use the provided scripts:
- **Windows**: Double-click `start_server.bat`
- **Linux/Mac**: Run `bash start_server.sh`

### Step 4: Open Frontend

1. **Chatbot Widget**: Open `frontend/index.html` in your browser
2. **Admin Dashboard**: Open `frontend/admin/index.html` in your browser

### Step 5: Test the System

1. In the chatbot, try asking:
   - "Fee deadline eppudu?" (Telugu)
   - "What is the fee deadline?" (English)
   - "Scholarship form link kavali" (Telugu)
   - "When are the exams?" (English)

2. In the admin dashboard:
   - View the knowledge base entries
   - Check unanswered queries
   - Add a new FAQ entry
   - Train from an unanswered query

## API Documentation

Once the server is running:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Configuration

### Environment Variables (Required for MySQL)

The `.env` file is already created in the project root. Update it with your MySQL credentials:

```env
# MySQL Configuration
SQLALCHEMY_DATABASE_URI=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/chatbot_db?charset=utf8mb4
```

**Important Steps for MySQL:**

1. **Create MySQL Database First:**
   ```sql
   CREATE DATABASE chatbot_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. **Update `.env` file:**
   - Replace `root` with your MySQL username
   - Replace `YOUR_PASSWORD` with your MySQL password
   - Replace `localhost` if MySQL is on different host
   - Replace `3306` if MySQL uses different port
   - Replace `chatbot_db` with your database name

3. **Example `.env` configuration:**
   ```env
   SQLALCHEMY_DATABASE_URI=mysql+pymysql://myuser:mypassword123@localhost:3306/chatbot_db?charset=utf8mb4
   ```

**For SQLite (Development only):**
```env
SQLALCHEMY_DATABASE_URI=sqlite:///./chatbot.db
```

See `MYSQL_SETUP.md` for detailed MySQL setup instructions.

## Troubleshooting

### Port Already in Use

If port 8000 is busy, change it:
```bash
uvicorn app.main:app --reload --port 8001
```

Then update `API_BASE_URL` in `frontend/chatbot.js` and `frontend/admin/admin.js`:
```javascript
const API_BASE_URL = 'http://localhost:8001/api';
```

### Database Errors

**For MySQL:**
1. Make sure MySQL server is running
2. Verify database exists: `SHOW DATABASES;` in MySQL
3. Check `.env` file has correct MySQL credentials
4. Ensure `pymysql` is installed: `pip install pymysql`
5. Run `python backend/init_database.py` again

**For SQLite:**
1. Delete `chatbot.db` file (if exists)
2. Run `python backend/init_database.py` again

### Frontend Not Connecting

1. Make sure backend is running on port 8000
2. Check browser console for errors
3. Verify CORS is enabled (default: allows all origins)

## Next Steps

1. **Add More FAQs**: Use admin dashboard to add campus-specific information
2. **Customize Responses**: Edit knowledge base entries with your college details
3. **Integrate**: Embed chatbot widget on your college website
4. **Deploy**: Follow production deployment guide in README.md

## Support

For issues:
- Check API docs at http://localhost:8000/docs
- Review README.md for detailed documentation
- Check browser console and server logs for errors

