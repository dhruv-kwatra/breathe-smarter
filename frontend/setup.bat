@echo off
REM Frontend installation and setup script for Windows

echo.
echo 🌱 Setting up Breathe Smarter Frontend...
echo.

REM Install dependencies
echo 📥 Installing dependencies...
call npm install

echo.
echo ✅ Frontend setup complete!
echo 📝 Next steps:
echo 1. Run: npm start
echo 2. Frontend will open at http://localhost:3000
echo.
pause
