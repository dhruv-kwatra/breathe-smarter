@echo off
REM Backend installation and setup script for Windows

echo.
echo 🌱 Setting up Breathe Smarter Backend...
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Create .env file
echo ⚙️ Creating .env file...
if not exist .env (
    copy .env.example .env
    echo ✓ .env created - please update with your API keys
)

echo.
echo ✅ Backend setup complete!
echo 📝 Next steps:
echo 1. Update .env with your API keys
echo 2. Run: python app.py
echo.
pause
