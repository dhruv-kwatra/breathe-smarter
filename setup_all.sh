#!/bin/bash
# Complete setup script for entire project

set -e  # Exit on error

echo "🌱 Breathe Smarter - Complete Setup"
echo "===================================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "⚠️  Node.js is required for frontend but not installed."
fi

# Backend Setup
echo ""
echo "📦 Setting up Backend..."
cd backend

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install -r requirements.txt

if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "⚠️  .env created - please update with your API keys"
fi

cd ..

# Frontend Setup
if command -v npm &> /dev/null; then
    echo ""
    echo "📦 Setting up Frontend..."
    cd frontend
    npm install
    cd ..
fi

# Data Setup
echo ""
echo "📁 Setting up Data directories..."
mkdir -p data
mkdir -p model

# Model Training
echo ""
echo "🤖 Training ML model..."
cd model
source ../backend/venv/bin/activate
python3 train_model.py
cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Update backend/.env with your API keys"
echo "2. Run backend: cd backend && source venv/bin/activate && python app.py"
echo "3. Run frontend: cd frontend && npm start"
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
