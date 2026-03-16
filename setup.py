#!/usr/bin/env python3
"""
Breathe Smarter - Complete Project Setup Script
Initializes all components and checks dependencies
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def check_python():
    """Check Python version"""
    print("🐍 Checking Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    print("✗ Python 3.8+ required")
    return False

def check_nodejs():
    """Check Node.js installation"""
    print("\n📦 Checking Node.js...")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        print(f"✓ {result.stdout.strip()}")
        return True
    except FileNotFoundError:
        print("✗ Node.js not found. Install from https://nodejs.org/")
        return False

def setup_backend():
    """Setup backend"""
    print_header("Setting Up Backend")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("✗ Backend directory not found")
        return False
    
    os.chdir("backend")
    
    # Check if venv exists
    if not Path("venv").exists():
        print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"])
    
    # Activate venv and install
    venv_python = Path("venv/bin/python") if os.name != 'nt' else Path("venv/Scripts/python.exe")
    
    print("Installing dependencies...")
    subprocess.run([str(venv_python), "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Check for .env
    if not Path(".env").exists():
        if Path(".env.example").exists():
            subprocess.run(["cp" if os.name != 'nt' else "copy", ".env.example", ".env"])
            print("⚠️  .env created - please update with your API keys")
        else:
            print("✗ .env.example not found")
    
    os.chdir("..")
    print("✓ Backend setup complete!")
    return True

def setup_frontend():
    """Setup frontend"""
    print_header("Setting Up Frontend")
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("✗ Frontend directory not found")
        return False
    
    os.chdir("frontend")
    
    print("Installing dependencies...")
    subprocess.run(["npm", "install"])
    
    os.chdir("..")
    print("✓ Frontend setup complete!")
    return True

def setup_data():
    """Setup data directory"""
    print_header("Setting Up Data")
    
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    print("✓ Data directory ready")
    return True

def setup_model():
    """Setup model directory"""
    print_header("Setting Up ML Model")
    
    model_dir = Path("model")
    model_dir.mkdir(exist_ok=True)
    
    print("✓ Model directory ready")
    print("ℹ️  Run 'python model/train_model.py' to train the model")
    return True

def main():
    """Main setup function"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   🌱 Breathe Smarter - Project Setup                    ║
    ║   AI-Powered Hyperlocal Air Quality Platform             ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Check prerequisites
    print_header("Checking Prerequisites")
    
    if not check_python():
        print("❌ Setup failed - Python requirement not met")
        return False
    
    if not check_nodejs():
        print("⚠️  Node.js not found - skipping frontend setup")
    
    # Setup components
    try:
        setup_data()
        setup_model()
        
        if not setup_backend():
            return False
        
        if check_nodejs() and not setup_frontend():
            print("⚠️  Frontend setup failed - skipping")
        
        print_header("Setup Complete! 🎉")
        
        print("""
        Next steps:
        
        1️⃣  Update API Keys:
            - Edit backend/.env
            - Add WAQI_API_KEY and OPENWEATHER_API_KEY
        
        2️⃣  Train ML Model:
            - Run: python model/train_model.py
        
        3️⃣  Start Backend:
            - cd backend
            - python app.py
            - Backend runs on http://localhost:8000
        
        4️⃣  Start Frontend:
            - cd frontend
            - npm start
            - Frontend opens at http://localhost:3000
        
        📚 Documentation:
            - Setup Guide: SETUP.md
            - Quick Start: QUICKSTART.md
            - API Docs: backend/API_DOCS.md
            - Frontend: frontend/FRONTEND.md
            - ML Guide: model/MODEL_GUIDE.md
        
        Happy coding! 🚀
        """)
        
        return True
        
    except Exception as e:
        print(f"❌ Setup failed with error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
