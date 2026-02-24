"""
Authentication Routes - User and Admin Login/Registration
"""
from flask import Blueprint, render_template, request, session, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from bcrypt import hashpw, checkpw, gensalt
import re
import config

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

def get_db_connection():
    """Create database connection"""
    try:
        conn = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            database=config.DB_NAME
        )
        return conn
    except Error as e:
        print(f"Error: {e}")
        return None

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False
    return True

# ======================== USER REGISTRATION ========================

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        # Validation
        if not name or not email or not password:
            flash('All fields are required!', 'danger')
            return redirect(url_for('auth.register'))

        if not validate_email(email):
            flash('Invalid email format!', 'danger')
            return redirect(url_for('auth.register'))

        if not validate_password(password):
            flash('Password must be at least 6 characters!', 'danger')
            return redirect(url_for('auth.register'))

        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('auth.register'))

        # Hash password
        hashed_password = hashpw(password.encode('utf-8'), gensalt(config.BCRYPT_LOG_ROUNDS))

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                
                # Check if email already exists
                query_check = "SELECT id FROM users WHERE email = %s"
                cursor.execute(query_check, (email,))
                existing_user = cursor.fetchone()

                if existing_user:
                    flash('Email already registered! Please login.', 'warning')
                    cursor.close()
                    conn.close()
                    return redirect(url_for('auth.login'))

                # Insert new user
                query_insert = """
                    INSERT INTO users (name, email, password) 
                    VALUES (%s, %s, %s)
                """
                cursor.execute(query_insert, (name, email, hashed_password))
                conn.commit()

                flash('Registration successful! Please login.', 'success')
                cursor.close()
                conn.close()
                return redirect(url_for('auth.login'))

            except Error as e:
                flash(f'Error: {str(e)}', 'danger')
                conn.close()
        else:
            flash('Database connection failed!', 'danger')

        return redirect(url_for('auth.register'))

    return render_template('auth/register.html')

# ======================== USER LOGIN ========================

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Email and password are required!', 'danger')
            return redirect(url_for('auth.login'))

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                query = "SELECT id, name, email, password FROM users WHERE email = %s"
                cursor.execute(query, (email,))
                user = cursor.fetchone()
                cursor.close()
                conn.close()

                if user and checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                    session['user_id'] = user['id']
                    session['user_name'] = user['name']
                    session['user_email'] = user['email']
                    session.permanent = True
                    flash(f'Welcome back, {user["name"]}!', 'success')
                    return redirect(url_for('user.dashboard'))
                else:
                    flash('Invalid email or password!', 'danger')
            except Error as e:
                flash(f'Error: {str(e)}', 'danger')
                conn.close()
        else:
            flash('Database connection failed!', 'danger')

        return redirect(url_for('auth.login'))

    return render_template('auth/login.html')

# ======================== ADMIN LOGIN ========================

@auth_bp.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    """Admin login route"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        if not username or not password:
            flash('Username and password are required!', 'danger')
            return redirect(url_for('auth.admin_login'))

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                query = "SELECT id, username, password, email FROM admin WHERE username = %s"
                cursor.execute(query, (username,))
                admin = cursor.fetchone()
                cursor.close()
                conn.close()

                if admin and checkpw(password.encode('utf-8'), admin['password'].encode('utf-8')):
                    session['admin_id'] = admin['id']
                    session['admin_name'] = admin['username']
                    session['admin_email'] = admin['email']
                    session.permanent = True
                    flash(f'Welcome, {admin["username"]}!', 'success')
                    return redirect(url_for('admin.dashboard'))
                else:
                    flash('Invalid username or password!', 'danger')
            except Error as e:
                flash(f'Error: {str(e)}', 'danger')
                conn.close()
        else:
            flash('Database connection failed!', 'danger')

        return redirect(url_for('auth.admin_login'))

    return render_template('auth/admin_login.html')

# ======================== LOGOUT ========================

@auth_bp.route('/logout')
def logout():
    """Logout route for both users and admins"""
    session.clear()
    flash('You have been logged out successfully!', 'success')
    return redirect(url_for('index'))
