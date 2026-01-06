@echo off
cd /d "%~dp0"

echo ================================================
echo   Language Agnostic Campus Chatbot - Launcher
echo ================================================
echo.

:: Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found! 
    echo Please install Python 3.8+ and ensure it is added to your system PATH.
    pause
    exit /b
)

:: Check/Create Virtual Environment
if not exist "venv\Scripts\activate.bat" (
    echo [INFO] Virtual environment not found. Creating one...
    python -m venv venv
    
    echo [INFO] Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo [INFO] Virtual environment found. Activating...
    call venv\Scripts\activate.bat
)

echo [INFO] Installing/Updating dependencies...
pip install -r requirements.txt

:: Initialize Database
echo.
echo [INFO] Initializing database...
:: Check if backend folder exists
if not exist "backend" (
    echo [ERROR] Backend directory not found!
    pause
    exit /b
)

cd backend
python init_database.py
if %errorlevel% neq 0 (
    echo [ERROR] Database initialization failed.
    pause
    exit /b
)
cd ..

:: Start Server
echo.
echo ================================================
echo   Starting Server...
echo   Backend: http://localhost:8000
echo   Docs:    http://localhost:8000/docs
echo ================================================
echo.

cd backend
echo [INFO] Opening frontend in default browser...
start "" "http://localhost:8000"

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
