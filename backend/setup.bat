@echo off
echo ========================================
echo   AI Event Management Backend Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed
python --version

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
if exist "venv" (
    echo Virtual environment already exists
) else (
    python -m venv venv
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo.
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo 📚 Installing dependencies...
pip install -r requirements.txt

REM Create necessary directories
echo.
echo 📁 Creating directories...
if not exist "uploads" mkdir uploads
if not exist "logs" mkdir logs
if not exist "models" mkdir models

REM Check configuration files
echo.
echo 🔧 Checking configuration files...

if not exist ".env" (
    echo ⚠️  Creating .env file from template...
    copy .env.template .env
    echo ✅ .env file created. Please edit it with your configuration.
) else (
    echo ✅ .env file exists
)

if not exist "firebase-service-account.json" (
    echo ⚠️  Firebase service account file not found!
    echo Please create firebase-service-account.json with your Firebase credentials
    echo You can use firebase-service-account.json.template as a reference
    echo.
    echo Steps to get Firebase service account:
    echo 1. Go to Firebase Console ^> Project Settings ^> Service Accounts
    echo 2. Click "Generate New Private Key"
    echo 3. Save the JSON file as firebase-service-account.json
    echo.
) else (
    echo ✅ Firebase service account file exists
)

REM Test basic imports
echo.
echo 🧪 Testing basic imports...
python -c "import fastapi, uvicorn, firebase_admin, sklearn; print('✅ All required packages imported successfully')" 2>nul
if errorlevel 1 (
    echo ❌ Some packages failed to import. Please check the installation.
) else (
    echo ✅ All packages imported successfully
)

echo.
echo ========================================
echo           Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Configure your .env file with proper values
echo 2. Add your firebase-service-account.json file
echo 3. Run: start_server.bat to start the server
echo 4. Visit: http://localhost:8000/docs for API documentation
echo.
echo For testing, run: python test_api.py
echo.
pause