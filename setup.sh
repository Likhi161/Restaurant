#!/bin/bash

# Restaurant Management System - Setup Script for Linux/Mac

echo ""
echo "========================================="
echo "Restaurant Management System Setup"
echo "========================================="
echo ""

# Check if Python3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed"
    echo "Please install Python3 first:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-venv"
    echo "  Mac: brew install python3"
    exit 1
fi

echo "[1/4] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "Error: Failed to create virtual environment"
    exit 1
fi

echo "[2/4] Activating virtual environment..."
source venv/bin/activate

echo "[3/4] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo "[4/4] Setup complete!"
echo ""
echo "========================================="
echo "Next Steps:"
echo "========================================="
echo ""
echo "1. Configure database in config.py:"
echo "   - DB_HOST: localhost"
echo "   - DB_USER: root (or your MySQL user)"
echo "   - DB_PASSWORD: your MySQL password"
echo "   - DB_NAME: restaurant_db"
echo ""
echo "2. Setup MySQL database:"
echo "   - Open MySQL Command Line"
echo "   - Run: SOURCE database.sql;"
echo "   - Or use MySQL Workbench to import database.sql"
echo ""
echo "3. Activate virtual environment:"
echo "   - Run: source venv/bin/activate"
echo ""
echo "4. Run the application:"
echo "   - Run: python app.py"
echo "   - Access: http://127.0.0.1:5000"
echo ""
echo "5. Admin Login:"
echo "   - Username: admin"
echo "   - Password: admin123"
echo ""
echo "========================================="
echo ""
