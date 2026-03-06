#!/bin/bash
# Backend installation and setup script

echo "🌱 Setting up Breathe Smarter Backend..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv
source venv/bin/activate || venv\Scripts\activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create .env file
echo "⚙️ Creating .env file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ .env created - please update with your API keys"
fi

echo "✅ Backend setup complete!"
echo "📝 Next steps:"
echo "1. Update .env with your API keys"
echo "2. Run: python app.py"
