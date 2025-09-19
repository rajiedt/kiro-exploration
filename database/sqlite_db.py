#!/usr/bin/env python3
"""
SQLite database manager implementation.
"""

import sqlite3
from typing import Optional, Dict, Any
from .base import DatabaseManager


class SQLiteManager(DatabaseManager):
    """SQLite database manager."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize SQLite manager."""
        super().__init__(config)
        self.db_path = config.get('database', 'subscribers.db')
    
    def connect(self):
        """Establish SQLite connection."""
        try:
            self._connection = sqlite3.connect(self.db_path)
            self._connection.row_factory = sqlite3.Row  # Enable dict-like access
            return self._connection
        except sqlite3.Error as e:
            raise Exception(f"SQLite connection error: {e}")
    
    def disconnect(self):
        """Close SQLite connection."""
        if self._connection:
            self._connection.close()
            self._connection = None
    
    def init_db(self):
        """Initialize SQLite database tables."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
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
        
        self._connection.commit()
    
    def add_subscriber(self, email: str) -> Optional[str]:
        """Add a new subscriber to SQLite database."""
        if not self.is_valid_email(email):
            return None
        
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            access_token = self.generate_access_token(email)
            cursor.execute(
                'INSERT INTO subscribers (email, access_token) VALUES (?, ?)',
                (email.lower().strip(), access_token)
            )
            self._connection.commit()
            return access_token
        except sqlite3.IntegrityError:
            # Email already exists, return existing token
            cursor.execute('SELECT access_token FROM subscribers WHERE email = ?', (email.lower().strip(),))
            result = cursor.fetchone()
            return result['access_token'] if result else None
        except sqlite3.Error as e:
            self._connection.rollback()
            raise Exception(f"SQLite error adding subscriber: {e}")
    
    def verify_access_token(self, token: str) -> Optional[str]:
        """Verify access token in SQLite database."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute(
                'SELECT email FROM subscribers WHERE access_token = ? AND is_active = 1',
                (token,)
            )
            result = cursor.fetchone()
            return result['email'] if result else None
        except sqlite3.Error as e:
            raise Exception(f"SQLite error verifying token: {e}")
    
    def get_subscriber_count(self) -> int:
        """Get total number of active subscribers."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) as count FROM subscribers WHERE is_active = 1')
            result = cursor.fetchone()
            return result['count'] if result else 0
        except sqlite3.Error as e:
            raise Exception(f"SQLite error getting subscriber count: {e}")
    
    def deactivate_subscriber(self, email: str) -> bool:
        """Deactivate a subscriber account."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute(
                'UPDATE subscribers SET is_active = 0 WHERE email = ?',
                (email.lower().strip(),)
            )
            self._connection.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            self._connection.rollback()
            raise Exception(f"SQLite error deactivating subscriber: {e}")
    
    def get_all_subscribers(self) -> list:
        """Get all subscribers (admin function)."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute('''
                SELECT id, email, subscribed_at, is_active 
                FROM subscribers 
                ORDER BY subscribed_at DESC
            ''')
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            raise Exception(f"SQLite error getting all subscribers: {e}")