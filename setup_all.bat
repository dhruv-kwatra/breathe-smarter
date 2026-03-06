@echo off
REM Complete setup script for Windows

setlocal enabledelayedexpansion

echo.
echo 🌱 Breathe Smarter - Complete Setup (Windows)
echo =============================================

REM Check Python
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python is required but not installed.
    pause
    exit /b 1
)

REM Check Node.js
where npm >nul 2>nul
set npm_installed=0
if %errorlevel% equ 0 (
    set npm_installed=1
    echo ✓ Node.js found
)

REM Backend Setup
echo.
echo 📦 Setting up Backend...
cd backend

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

call venv\Scripts\activate.bat
pip install -r requirements.txt

if not exist ".env" (
    copy .env.example .env
    echo ⚠️  .env created - please update with your API keys
)

cd ..

REM Frontend Setup
if %npm_installed% equ 1 (
    echo.
    echo 📦 Setting up Frontend...
    cd frontend
    call npm install
    cd ..
) else (
    echo ⚠️  Node.js not found - skipping frontend setup
)

REM Data Setup
echo.
echo 📁 Setting up Data directories...
if not exist "data" mkdir data
if not exist "model" mkdir model

REM Model Training
echo.
echo 🤖 Training ML model...
cd model
cd ..\backend
call venv\Scripts\activate.bat
cd ..\model
python train_model.py
cd ..

echo.
echo ✅ Setup complete!
echo.
echo Next steps:
echo 1. Update backend\.env with your API keys
echo 2. Run backend: cd backend ^&^& venv\Scripts\activate.bat ^&^& python app.py
echo 3. Run frontend: cd frontend ^&^& npm start
echo.
echo Frontend: http://localhost:3000
echo Backend: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
pause
