#!/usr/bin/env python3
"""
Simple Flask web application for Python Tutorial access with email subscription.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import hashlib
import secrets
from datetime import datetime
import re

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Database setup
def init_db():
    """Initialize the SQLite database."""
    try:
        conn = sqlite3.connect('subscribers.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscribers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                access_token TEXT UNIQUE NOT NULL,
                subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        
        # Create indexes for better performance
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_email ON subscribers(email)
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_access_token ON subscribers(access_token)
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Database initialized successfully!")
        
    except sqlite3.Error as e:
        print(f"❌ Database initialization error: {e}")
        raise

def is_valid_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def generate_access_token(email):
    """Generate a unique access token for the subscriber."""
    return hashlib.sha256(f"{email}{secrets.token_hex(16)}".encode()).hexdigest()[:32]

def ensure_db_exists():
    """Ensure database exists and is initialized."""
    import os
    if not os.path.exists('subscribers.db'):
        print("Database file not found. Initializing...")
        init_db()

def add_subscriber(email):
    """Add a new subscriber to the database."""
    if not is_valid_email(email):
        return None
    
    ensure_db_exists()
    
    conn = sqlite3.connect('subscribers.db')
    cursor = conn.cursor()
    
    try:
        access_token = generate_access_token(email)
        cursor.execute(
            'INSERT INTO subscribers (email, access_token) VALUES (?, ?)',
            (email, access_token)
        )
        conn.commit()
        return access_token
    except sqlite3.IntegrityError:
        # Email already exists
        cursor.execute('SELECT access_token FROM subscribers WHERE email = ?', (email,))
        result = cursor.fetchone()
        return result[0] if result else None
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):
            print("Table not found. Reinitializing database...")
            conn.close()
            init_db()
            return add_subscriber(email)  # Retry after initialization
        else:
            raise
    finally:
        conn.close()

def verify_access_token(token):
    """Verify if the access token is valid."""
    ensure_db_exists()
    
    conn = sqlite3.connect('subscribers.db')
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'SELECT email FROM subscribers WHERE access_token = ? AND is_active = 1',
            (token,)
        )
        result = cursor.fetchone()
        return result[0] if result else None
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):
            print("Table not found. Reinitializing database...")
            conn.close()
            init_db()
            return None  # Token won't exist in new database
        else:
            raise
    finally:
        conn.close()

@app.route('/')
def index():
    """Home page with subscription form."""
    return render_template('index.html')

@app.route('/subscribe', methods=['POST'])
def subscribe():
    """Handle email subscription."""
    email = request.form.get('email', '').strip().lower()
    
    if not email:
        flash('Please enter an email address.', 'error')
        return redirect(url_for('index'))
    
    if not is_valid_email(email):
        flash('Please enter a valid email address.', 'error')
        return redirect(url_for('index'))
    
    access_token = add_subscriber(email)
    
    if access_token:
        session['access_token'] = access_token
        session['email'] = email
        flash('Successfully subscribed! Welcome to the Python Tutorial.', 'success')
        return redirect(url_for('tutorial'))
    else:
        flash('An error occurred. Please try again.', 'error')
        return redirect(url_for('index'))

@app.route('/access')
def access_page():
    """Access page for existing subscribers."""
    return render_template('access.html')

@app.route('/verify', methods=['POST'])
def verify():
    """Verify access token."""
    token = request.form.get('token', '').strip()
    
    if not token:
        flash('Please enter your access token.', 'error')
        return redirect(url_for('access_page'))
    
    email = verify_access_token(token)
    
    if email:
        session['access_token'] = token
        session['email'] = email
        return redirect(url_for('tutorial'))
    else:
        flash('Invalid access token. Please check and try again.', 'error')
        return redirect(url_for('access_page'))

@app.route('/tutorial')
def tutorial():
    """Main tutorial page - requires valid subscription."""
    if 'access_token' not in session:
        flash('Please subscribe or enter your access token to access the tutorial.', 'error')
        return redirect(url_for('index'))
    
    # Verify token is still valid
    email = verify_access_token(session['access_token'])
    if not email:
        session.clear()
        flash('Your session has expired. Please subscribe again.', 'error')
        return redirect(url_for('index'))
    
    return render_template('tutorial.html', email=email)

@app.route('/concepts')
def concepts():
    """Python concepts page."""
    if 'access_token' not in session:
        return redirect(url_for('index'))
    
    return render_template('concepts.html')

@app.route('/exercises')
def exercises():
    """Python exercises page."""
    if 'access_token' not in session:
        return redirect(url_for('index'))
    
    return render_template('exercises.html')

@app.route('/logout')
def logout():
    """Clear session and logout."""
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    print("Starting Python Tutorial Web Application...")
    print("Initializing database...")
    init_db()
    print("Database ready!")
    print("Access the application at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    app.run(debug=True, host='0.0.0.0', port=5000)