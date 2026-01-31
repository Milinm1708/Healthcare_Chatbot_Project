@echo off
REM AI Healthcare Chatbot - Windows Setup Script

echo ==================================================
echo    AI Healthcare Chatbot - Setup Script
echo ==================================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo OK Python found: %PYTHON_VERSION%
echo.

REM Create virtual environment
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo OK Virtual environment created
) else (
    echo OK Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo OK Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo OK Dependencies installed
echo.

REM Run migrations
echo Setting up database...
python manage.py makemigrations
python manage.py migrate
echo OK Database setup complete
echo.

REM Create superuser
echo ==================================================
echo    Creating Admin User
echo ==================================================
echo.
echo Please create an admin user to access the chatbot.
echo You will use these credentials to login.
echo.
python manage.py createsuperuser
echo.

REM Final instructions
echo ==================================================
echo    Setup Complete! 🎉
echo ==================================================
echo.
echo To start the server, run:
echo    python manage.py runserver
echo.
echo Then open your browser at:
echo    http://127.0.0.1:8000/
echo.
echo Login with the credentials you just created.
echo.
echo Happy chatting! 🏥
echo ==================================================
echo.
pause
