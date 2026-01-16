@echo off
echo Starting AI Event Management Backend Server...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check if Firebase service account file exists
if not exist "firebase-service-account.json" (
    echo.
    echo WARNING: Firebase service account file not found!
    echo Please create firebase-service-account.json with your Firebase credentials
    echo You can use firebase-service-account.json.template as a reference
    echo.
    pause
)

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please create .env file with your configuration
    echo You can use .env.template as a reference
    echo.
)

REM Start the server
echo.
echo Starting FastAPI server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause