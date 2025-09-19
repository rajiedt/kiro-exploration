#!/usr/bin/env python3
"""
Updated Flask application with database abstraction layer.
This version supports SQLite, MySQL, and PostgreSQL through a unified interface.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime
import os

# Import our database components
from database.factory import DatabaseFactory
from config import config

app = Flask(__name__)

# Load configuration
config_name = os.environ.get('FLASK_ENV', 'development')
app.config.from_object(config[config_name])

# Initialize database manager
db_manager = None

def get_db_manager():
    """Get database manager instance."""
    global db_manager
    if db_manager is None:
        db_type = app.config.get('DATABASE_TYPE', 'sqlite')
        db_config = config[config_name].get_database_config()
        db_manager = DatabaseFactory.create_manager(db_type, db_config)
        
        # Initialize database tables
        with db_manager:
            db_manager.init_db()
    
    return db_manager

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
    
    try:
        db = get_db_manager()
        with db:
            if not db.is_valid_email(email):
                flash('Please enter a valid email address.', 'error')
                return redirect(url_for('index'))
            
            access_token = db.add_subscriber(email)
            
            if access_token:
                session['access_token'] = access_token
                session['email'] = email
                flash('Successfully subscribed! Welcome to the Python Tutorial.', 'success')
                return redirect(url_for('tutorial'))
            else:
                flash('An error occurred. Please try again.', 'error')
                return redirect(url_for('index'))
                
    except Exception as e:
        app.logger.error(f"Error in subscribe: {e}")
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
    
    try:
        db = get_db_manager()
        with db:
            email = db.verify_access_token(token)
            
            if email:
                session['access_token'] = token
                session['email'] = email
                return redirect(url_for('tutorial'))
            else:
                flash('Invalid access token. Please check and try again.', 'error')
                return redirect(url_for('access_page'))
                
    except Exception as e:
        app.logger.error(f"Error in verify: {e}")
        flash('An error occurred. Please try again.', 'error')
        return redirect(url_for('access_page'))

@app.route('/tutorial')
def tutorial():
    """Main tutorial page - requires valid subscription."""
    if 'access_token' not in session:
        flash('Please subscribe or enter your access token to access the tutorial.', 'error')
        return redirect(url_for('index'))
    
    try:
        # Verify token is still valid
        db = get_db_manager()
        with db:
            email = db.verify_access_token(session['access_token'])
            
            if not email:
                session.clear()
                flash('Your session has expired. Please subscribe again.', 'error')
                return redirect(url_for('index'))
            
            return render_template('tutorial.html', email=email)
            
    except Exception as e:
        app.logger.error(f"Error in tutorial: {e}")
        session.clear()
        flash('An error occurred. Please try again.', 'error')
        return redirect(url_for('index'))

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

@app.route('/admin/stats')
def admin_stats():
    """Admin page showing subscriber statistics."""
    # Simple admin check - in production, implement proper authentication
    if not session.get('is_admin'):
        flash('Access denied.', 'error')
        return redirect(url_for('index'))
    
    try:
        db = get_db_manager()
        with db:
            total_subscribers = db.get_subscriber_count()
            all_subscribers = db.get_all_subscribers()
            
        return render_template('admin_stats.html', 
                             total_subscribers=total_subscribers,
                             subscribers=all_subscribers)
    except Exception as e:
        app.logger.error(f"Error in admin_stats: {e}")
        flash('Error loading statistics.', 'error')
        return redirect(url_for('index'))

@app.route('/logout')
def logout():
    """Clear session and logout."""
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/health')
def health_check():
    """Health check endpoint."""
    try:
        db = get_db_manager()
        with db:
            # Simple database connectivity test
            db.get_subscriber_count()
        
        return {
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'database': app.config.get('DATABASE_TYPE', 'sqlite'),
            'version': app.config.get('APP_VERSION', '1.0.0')
        }
    except Exception as e:
        app.logger.error(f"Health check failed: {e}")
        return {
            'status': 'unhealthy',
            'timestamp': datetime.utcnow().isoformat(),
            'error': str(e)
        }, 500

if __name__ == '__main__':
    # Set up logging for development
    if app.config['DEBUG']:
        import logging
        logging.basicConfig(level=logging.INFO)
    
    app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=5000)