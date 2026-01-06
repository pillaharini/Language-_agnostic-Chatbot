# How to Run the Chatbot on a New System

## Prerequisites
1.  **Python 3.10+** installed.
2.  **Internet Connection** (for installing dependencies and GROQ API access).

## Setup Instructions

1.  **Unzip the project** to a desired location.
2.  **Open a terminal** inside the project folder (`Language Agnostic Chatbot`).

3.  **Create a Virtual Environment** (Optional but recommended):
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Verify Configuration**:
    *   Check that the `.env` file exists and contains your `GROQ_API_KEY`.
    *   Ensure `chatbot.db` is present (this file contains your users, chat logs, and training data).

## Running the Application

You need to run **two** separate terminals (one for Backend, one for Frontend).

### Terminal 1: Backend Server
```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
*Wait until you see "Application startup complete".*

### Terminal 2: Frontend Server
```bash
cd frontend
python -m http.server 8080
```

## Accessing the Chatbot
*   **Chat Interface:** [http://localhost:8080](http://localhost:8080)
*   **Admin Panel:** [http://localhost:8080/admin/login.html](http://localhost:8080/admin/login.html)
*   **API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

## Default Credentials
*   **Username:** `admin`
*   **Password:** `admin123`

## Troubleshooting
*   **"Decommissioned Model" Error:** If the AI stops working, check `backend/app/services/groq_service.py` and ensure the model name is valid (currently `llama-3.3-70b-versatile`).
*   **Database Errors:** If data seems missing, ensure `chatbot.db` was correctly copied/unzipped.
