#!/usr/bin/env python3
"""
PostgreSQL database manager implementation.
"""

from typing import Optional, Dict, Any
from .base import DatabaseManager

try:
    import psycopg2
    from psycopg2 import sql, Error as PostgreSQLError
    from psycopg2.extras import RealDictCursor
    POSTGRESQL_AVAILABLE = True
except ImportError:
    POSTGRESQL_AVAILABLE = False
    PostgreSQLError = Exception


class PostgreSQLManager(DatabaseManager):
    """PostgreSQL database manager."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize PostgreSQL manager."""
        super().__init__(config)
        
        if not POSTGRESQL_AVAILABLE:
            raise ImportError(
                "PostgreSQL adapter not available. Install with: pip install psycopg2-binary"
            )
        
        self.host = config.get('host', 'localhost')
        self.port = config.get('port', 5432)
        self.database = config.get('database', 'python_tutorial')
        self.user = config.get('user', 'postgres')
        self.password = config.get('password', '')
        self.sslmode = config.get('sslmode', 'prefer')
    
    def connect(self):
        """Establish PostgreSQL connection."""
        try:
            self._connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password,
                sslmode=self.sslmode,
                cursor_factory=RealDictCursor
            )
            self._connection.autocommit = False
            return self._connection
        except PostgreSQLError as e:
            raise Exception(f"PostgreSQL connection error: {e}")
    
    def disconnect(self):
        """Close PostgreSQL connection."""
        if self._connection and not self._connection.closed:
            self._connection.close()
            self._connection = None
    
    def init_db(self):
        """Initialize PostgreSQL database tables."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            # Create subscribers table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS subscribers (
                    id SERIAL PRIMARY KEY,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    access_token VARCHAR(32) UNIQUE NOT NULL,
                    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT TRUE
                )
            ''')
            
            # Create indexes for better performance
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_subscribers_email ON subscribers(email)
            ''')
            
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_subscribers_access_token ON subscribers(access_token)
            ''')
            
            self._connection.commit()
        except PostgreSQLError as e:
            self._connection.rollback()
            raise Exception(f"PostgreSQL error initializing database: {e}")
        finally:
            cursor.close()
    
    def add_subscriber(self, email: str) -> Optional[str]:
        """Add a new subscriber to PostgreSQL database."""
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
        except psycopg2.IntegrityError:
            # Email already exists, return existing token
            self._connection.rollback()
            cursor.execute('SELECT access_token FROM subscribers WHERE email = %s', (email.lower().strip(),))
            result = cursor.fetchone()
            return result['access_token'] if result else None
        except PostgreSQLError as e:
            self._connection.rollback()
            raise Exception(f"PostgreSQL error adding subscriber: {e}")
        finally:
            cursor.close()
    
    def verify_access_token(self, token: str) -> Optional[str]:
        """Verify access token in PostgreSQL database."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute(
                'SELECT email FROM subscribers WHERE access_token = %s AND is_active = TRUE',
                (token,)
            )
            result = cursor.fetchone()
            return result['email'] if result else None
        except PostgreSQLError as e:
            raise Exception(f"PostgreSQL error verifying token: {e}")
        finally:
            cursor.close()
    
    def get_subscriber_count(self) -> int:
        """Get total number of active subscribers."""
        if not self._connection:
            self.connect()
        
        cursor = self._connection.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) as count FROM subscribers WHERE is_active = TRUE')
            result = cursor.fetchone()
            return result['count'] if result else 0
        except PostgreSQLError as e:
            raise Exception(f"PostgreSQL error getting subscriber count: {e}")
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
        except PostgreSQLError as e:
            self._connection.rollback()
            raise Exception(f"PostgreSQL error deactivating subscriber: {e}")
        finally:
            cursor.close()
    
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
        except PostgreSQLError as e:
            raise Exception(f"PostgreSQL error getting all subscribers: {e}")
        finally:
            cursor.close()
    
    def create_database(self):
        """Create the database if it doesn't exist (admin function)."""
        try:
            # Connect to default postgres database
            temp_connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database='postgres',
                user=self.user,
                password=self.password,
                sslmode=self.sslmode
            )
            temp_connection.autocommit = True
            
            cursor = temp_connection.cursor()
            
            # Check if database exists
            cursor.execute(
                "SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s",
                (self.database,)
            )
            
            if not cursor.fetchone():
                # Create database
                cursor.execute(
                    sql.SQL("CREATE DATABASE {} WITH ENCODING 'UTF8'").format(
                        sql.Identifier(self.database)
                    )
                )
            
            cursor.close()
            temp_connection.close()
            
        except PostgreSQLError as e:
            raise Exception(f"PostgreSQL error creating database: {e}")