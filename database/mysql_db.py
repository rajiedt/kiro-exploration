#!/usr/bin/env python3
"""
MySQL database manager implementation.
"""

from typing import Optional, Dict, Any
from .base import DatabaseManager

try:
    import mysql.connector
    from mysql.connector import Error as MySQLError
    MYSQL_AVAILABLE = True
except ImportError:
    MYSQL_AVAILABLE = False
    MySQLError = Exception


class MySQLManager(DatabaseManager):
    """MySQL database manager."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize MySQL manager."""
        super().__init__(config)
        
        if not MYSQL_AVAILABLE:
            raise ImportError(
                "MySQL connector not available. Install with: pip install mysql-connector-python"
            )
        
        self.host = config.get('host', 'localhost')
        self.port = config.get('port', 3306)
        self.database = config.get('database', 'python_tutorial')
        self.user = config.get('user', 'root')
        self.password = config.get('password', '')
        self.charset = config.get('charset', 'utf8mb4')
        self.collation = config.get('collation', 'utf8mb4_unicode_ci')
    
    def connect(self):
        """Establish MySQL connection."""
        try:
            self._connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password,
                charset=self.charset,
                collation=self.collation,
                autocommit=False,
                use_unicode=True
            )
            return self._connection
        except MySQLError as e:
            raise Exception(f"MySQL connection error: {e}")
    
    def disconnect(self):
        """Close MySQL connection."""
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self._connection = None
    
    def init_db(self):
        """Initialize MySQL database tables."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            # Create subscribers table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS subscribers (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    access_token VARCHAR(32) UNIQUE NOT NULL,
                    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT TRUE,
                    INDEX idx_email (email),
                    INDEX idx_access_token (access_token)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            ''')
            
            self._connection.commit()
        except MySQLError as e:
            self._connection.rollback()
            raise Exception(f"MySQL error initializing database: {e}")
        finally:
            cursor.close()
    
    def add_subscriber(self, email: str) -> Optional[str]:
        """Add a new subscriber to MySQL database."""
        if not self.is_valid_email(email):
            return None
        
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            access_token = self.generate_access_token(email)
            cursor.execute(
                'INSERT INTO subscribers (email, access_token) VALUES (%s, %s)',
                (email.lower().strip(), access_token)
            )
            self._connection.commit()
            return access_token
        except mysql.connector.IntegrityError:
            # Email already exists, return existing token
            self._connection.rollback()
            cursor.execute('SELECT access_token FROM subscribers WHERE email = %s', (email.lower().strip(),))
            result = cursor.fetchone()
            return result[0] if result else None
        except MySQLError as e:
            self._connection.rollback()
            raise Exception(f"MySQL error adding subscriber: {e}")
        finally:
            cursor.close()
    
    def verify_access_token(self, token: str) -> Optional[str]:
        """Verify access token in MySQL database."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute(
                'SELECT email FROM subscribers WHERE access_token = %s AND is_active = TRUE',
                (token,)
            )
            result = cursor.fetchone()
            return result[0] if result else None
        except MySQLError as e:
            raise Exception(f"MySQL error verifying token: {e}")
        finally:
            cursor.close()
    
    def get_subscriber_count(self) -> int:
        """Get total number of active subscribers."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) FROM subscribers WHERE is_active = TRUE')
            result = cursor.fetchone()
            return result[0] if result else 0
        except MySQLError as e:
            raise Exception(f"MySQL error getting subscriber count: {e}")
        finally:
            cursor.close()
    
    def deactivate_subscriber(self, email: str) -> bool:
        """Deactivate a subscriber account."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute(
                'UPDATE subscribers SET is_active = FALSE WHERE email = %s',
                (email.lower().strip(),)
            )
            self._connection.commit()
            return cursor.rowcount > 0
        except MySQLError as e:
            self._connection.rollback()
            raise Exception(f"MySQL error deactivating subscriber: {e}")
        finally:
            cursor.close()
    
    def get_all_subscribers(self) -> list:
        """Get all subscribers (admin function)."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor(dictionary=True)
        
        try:
            cursor.execute('''
                SELECT id, email, subscribed_at, is_active 
                FROM subscribers 
                ORDER BY subscribed_at DESC
            ''')
            return cursor.fetchall()
        except MySQLError as e:
            raise Exception(f"MySQL error getting all subscribers: {e}")
        finally:
            cursor.close()
    
    def create_database(self):
        """Create the database if it doesn't exist (admin function)."""
        try:
            # Connect without specifying database
            temp_connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password
            )
            
            cursor = temp_connection.cursor()
            cursor.execute(f'CREATE DATABASE IF NOT EXISTS {self.database} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
            temp_connection.commit()
            
            cursor.close()
            temp_connection.close()
            
        except MySQLError as e:
            raise Exception(f"MySQL error creating database: {e}")