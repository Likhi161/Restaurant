@echo off
REM Restaurant Management System - Setup Script for Windows

echo.
echo =========================================
echo Restaurant Management System Setup
echo =========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/4] Setup complete!
echo.
echo =========================================
echo Next Steps:
echo =========================================
echo.
echo 1. Configure database in config.py:
echo    - DB_HOST: localhost
echo    - DB_USER: root (or your MySQL user)
echo    - DB_PASSWORD: your MySQL password
echo    - DB_NAME: restaurant_db
echo.
echo 2. Setup MySQL database:
echo    - Open MySQL Command Line
echo    - Run: SOURCE database.sql;
echo    - Or import database.sql in MySQL Workbench
echo.
echo 3. Run the application:
echo    - Run: python app.py
echo    - Access: http://127.0.0.1:5000
echo.
echo 4. Admin Login:
echo    - Username: admin
echo    - Password: admin123
echo.
echo =========================================
echo.
pause
