@echo off
echo ========================================
echo   AI Event Management Backend Server
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install basic dependencies
echo 📚 Installing dependencies...
pip install fastapi uvicorn scikit-learn qrcode pillow numpy

REM Start the simple server (works without Firebase)
echo.
echo 🚀 Starting server on http://localhost:8000
echo 📖 API docs: http://localhost:8000/docs
echo 🛑 Press Ctrl+C to stop
echo.

python main_simple.py