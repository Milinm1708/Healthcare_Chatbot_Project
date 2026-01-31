#!/bin/bash

# AI Healthcare Chatbot - Setup Script
# This script automates the setup process

echo "=================================================="
echo "   AI Healthcare Chatbot - Setup Script"
echo "=================================================="
echo ""

# Check Python installation
echo "Checking Python installation..."
if command -v python3 &>/dev/null; then
    PYTHON_CMD=python3
elif command -v python &>/dev/null; then
    PYTHON_CMD=python
else
    echo "❌ Error: Python is not installed!"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "✅ Python found: $($PYTHON_CMD --version)"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    $PYTHON_CMD -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "✅ Virtual environment activated (Linux/Mac)"
elif [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
    echo "✅ Virtual environment activated (Windows Git Bash)"
else
    echo "⚠️  Please activate virtual environment manually:"
    echo "   Windows: venv\\Scripts\\activate"
    echo "   Linux/Mac: source venv/bin/activate"
fi
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Run migrations
echo "Setting up database..."
python manage.py makemigrations
python manage.py migrate
echo "✅ Database setup complete"
echo ""

# Create superuser prompt
echo "=================================================="
echo "   Creating Admin User"
echo "=================================================="
echo ""
echo "Please create an admin user to access the chatbot."
echo "You will use these credentials to login."
echo ""
python manage.py createsuperuser
echo ""

# Final instructions
echo "=================================================="
echo "   Setup Complete! 🎉"
echo "=================================================="
echo ""
echo "To start the server, run:"
echo "   python manage.py runserver"
echo ""
echo "Then open your browser at:"
echo "   http://127.0.0.1:8000/"
echo ""
echo "Login with the credentials you just created."
echo ""
echo "Happy chatting! 🏥"
echo "=================================================="
