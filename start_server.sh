#!/bin/bash

echo "Starting Language Agnostic Campus Chatbot..."
echo ""

cd backend

# Check virtual environment
if [ ! -d "../venv" ]; then
    echo "Virtual environment not found. Creating..."
    cd ..
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cd backend
else
    echo "Activating virtual environment..."
    source ../venv/bin/activate
fi

echo ""
echo "Initializing database..."
python init_database.py

echo ""
echo "Starting FastAPI server..."
echo "Server will be available at http://localhost:8000"
echo "API docs at http://localhost:8000/docs"
echo ""
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

