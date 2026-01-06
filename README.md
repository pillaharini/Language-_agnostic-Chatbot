# Language Agnostic Campus Chatbot

A multilingual, context-aware conversational assistant for campus information management, built for Smart India Hackathon 2024.

## 🚀 Quick Start (Automated)

The easiest way to run the project on a new Windows system is using the provided batch script.

1.  **Double-click `start_server.bat`**
    *   This script will automatically:
        *   Create a Python virtual environment.
        *   Install all dependencies.
        *   Initialize the SQLite database with sample data.
        *   Start the backend server on port 8000.

2.  **Access the Application**
    *   **Chatbot Interface**: Open `frontend/index.html` in your browser.
    *   **Admin Dashboard**: Open `frontend/admin/index.html` in your browser.
    *   **API Documentation**: Visit [http://localhost:8000/docs](http://localhost:8000/docs).

---

## 🛠️ Manual Installation (Detailed)

If you prefer to run things manually or are on a non-Windows system, follow these steps.

### 1. Prerequisites
*   Python 3.8 or higher installed and added to PATH.
*   Git (optional, for cloning).

### 2. Setup Environment

Open a terminal/command prompt in the project root directory.

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

The project uses SQLite by default. You need to initialize the database tables and seed sample data.

**Important**: Ensure `backend/app/models/models.py` exists. If you are setting this up on a new machine where this file is missing (due to gitignore issues), you must restore it or the server will fail.

```bash
cd backend
python init_database.py
```

This will create `chatbot.db` and populate it with 50+ FAQs.

### 5. Run the Server

```bash
# From the backend directory (ensure venv is active)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## � Project Structure

*   **`backend/`**: Contains the FastAPI application, database logic, and API endpoints.
    *   **`app/models`**: Database models (CRITICAL: Ensure `models.py` exists here).
    *   **`app/api`**: API route handlers.
    *   **`app/services`**: Business logic for NLP, translation, etc.
*   **`frontend/`**: Contains the HTML/JS/CSS for the chat interface and admin panel. (No build step required).

## 🔧 Configuration

*   **Database**: Defaults to `sqlite:///./chatbot.db`. To use MySQL, update `.env` or `backend/app/core/config.py`.
*   **API URL**: The frontend connects to `http://localhost:8000/api`. If you change the port, update `frontend/chatbot.js` and `frontend/admin/admin.js`.

## � Troubleshooting

*   **Server fails to start with `ModuleNotFoundError: No module named 'app.models'`**:
    *   This means `backend/app/models/models.py` is missing. Please check if it was excluded by `.gitignore` or restore it from the source.
    *   *Fix*: Ensure `backend/app/models/` contains `models.py`.

*   **Port 8000 already in use**:
    *   Run with a different port: `uvicorn app.main:app --reload --port 8001`
    *   Update the frontend `API_BASE_URL` to match (e.g., `http://localhost:8001/api`).

*   **Frontend says "Offline"**:
    *   Ensure the backend server is running.
    *   Check the browser console (F12) for CORS or connection errors.

## � Support

For issues, please contact the development team or check the Swagger docs at `/docs` for API details.
