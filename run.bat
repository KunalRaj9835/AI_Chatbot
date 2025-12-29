@echo off
echo ==========================================
echo   AI Chatbot - Starting Server
echo ==========================================
echo.

REM Set Python path
set PYTHONPATH=%cd%

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment and install dependencies
echo Installing dependencies...
call venv\Scripts\activate
pip install -r requirements.txt --quiet
echo.

REM Run the application
echo Starting Flask server...
echo Open your browser at: http://127.0.0.1:5000
echo Press Ctrl+C to stop the server
echo.
python frontend\app.py
