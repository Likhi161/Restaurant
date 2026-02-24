"""
Restaurant Management System - Flask Application
Main application entry point using Flask Blueprints
"""
from flask import Flask, render_template, session, redirect, url_for
import mysql.connector
from mysql.connector import Error
import os
from datetime import datetime
import config

app = Flask(__name__)

# Load configuration
app.config.from_object(config)

# Database connection helper
def get_db_connection():
    """Create and return database connection"""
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

# Register blueprints
from routes.auth import auth_bp
from routes.user import user_bp
from routes.admin import admin_bp

app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)

@app.context_processor
def inject_user():
    """Make user data available to all templates"""
    return {
        'user_logged_in': 'user_id' in session,
        'admin_logged_in': 'admin_id' in session,
        'current_user_id': session.get('user_id'),
        'current_admin_id': session.get('admin_id'),
        'current_user_name': session.get('user_name'),
        'current_admin_name': session.get('admin_name')
    }

@app.route('/')
def index():
    """Home page route"""
    if 'user_id' in session:
        return redirect(url_for('user.dashboard'))
    elif 'admin_id' in session:
        return redirect(url_for('admin.dashboard'))
    return render_template('index.html')

@app.route('/about')
def about():
    """About page route"""
    return render_template('about.html')

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Create upload folder if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=config.DEBUG, host='127.0.0.1', port=5000)
