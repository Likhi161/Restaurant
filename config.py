"""
Configuration settings for the Restaurant Management System
"""
import os
from datetime import timedelta

# Flask Configuration
DEBUG = True
SECRET_KEY = 'your-secret-key-change-in-production'
PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = '1234'
DB_NAME = 'restaurant_db'

# Session Configuration
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

# Upload Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

# Password hashing
BCRYPT_LOG_ROUNDS = 12
