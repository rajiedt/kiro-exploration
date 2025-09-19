#!/usr/bin/env python3
"""
Database factory for creating database manager instances.
"""

import os
from typing import Dict, Any
from .base import DatabaseManager
from .sqlite_db import SQLiteManager
from .mysql_db import MySQLManager
from .postgresql_db import PostgreSQLManager


class DatabaseFactory:
    """Factory class for creating database manager instances."""
    
    SUPPORTED_DATABASES = {
        'sqlite': SQLiteManager,
        'mysql': MySQLManager,
        'postgresql': PostgreSQLManager,
        'postgres': PostgreSQLManager,  # Alias for postgresql
    }
    
    @classmethod
    def create_manager(cls, db_type: str = None, config: Dict[str, Any] = None) -> DatabaseManager:
        """
        Create a database manager instance.
        
        Args:
            db_type: Database type ('sqlite', 'mysql', 'postgresql')
            config: Database configuration dictionary
            
        Returns:
            DatabaseManager instance
            
        Raises:
            ValueError: If database type is not supported
            ImportError: If required database driver is not available
        """
        # Get database type from environment or default to sqlite
        if db_type is None:
            db_type = os.environ.get('DATABASE_TYPE', 'sqlite').lower()
        
        # Get configuration from environment or use provided config
        if config is None:
            config = cls._get_config_from_env(db_type)
        
        # Validate database type
        if db_type not in cls.SUPPORTED_DATABASES:
            raise ValueError(
                f"Unsupported database type: {db_type}. "
                f"Supported types: {list(cls.SUPPORTED_DATABASES.keys())}"
            )
        
        # Create and return manager instance
        manager_class = cls.SUPPORTED_DATABASES[db_type]
        return manager_class(config)
    
    @classmethod
    def _get_config_from_env(cls, db_type: str) -> Dict[str, Any]:
        """Get database configuration from environment variables."""
        
        if db_type == 'sqlite':
            return {
                'database': os.environ.get('SQLITE_DATABASE', 'subscribers.db')
            }
        
        elif db_type == 'mysql':
            return {
                'host': os.environ.get('MYSQL_HOST', 'localhost'),
                'port': int(os.environ.get('MYSQL_PORT', 3306)),
                'database': os.environ.get('MYSQL_DATABASE', 'python_tutorial'),
                'user': os.environ.get('MYSQL_USER', 'root'),
                'password': os.environ.get('MYSQL_PASSWORD', ''),
                'charset': os.environ.get('MYSQL_CHARSET', 'utf8mb4'),
                'collation': os.environ.get('MYSQL_COLLATION', 'utf8mb4_unicode_ci')
            }
        
        elif db_type in ['postgresql', 'postgres']:
            return {
                'host': os.environ.get('POSTGRES_HOST', 'localhost'),
                'port': int(os.environ.get('POSTGRES_PORT', 5432)),
                'database': os.environ.get('POSTGRES_DATABASE', 'python_tutorial'),
                'user': os.environ.get('POSTGRES_USER', 'postgres'),
                'password': os.environ.get('POSTGRES_PASSWORD', ''),
                'sslmode': os.environ.get('POSTGRES_SSLMODE', 'prefer')
            }
        
        else:
            return {}
    
    @classmethod
    def get_supported_databases(cls) -> list:
        """Get list of supported database types."""
        return list(cls.SUPPORTED_DATABASES.keys())
    
    @classmethod
    def test_connection(cls, db_type: str, config: Dict[str, Any] = None) -> bool:
        """
        Test database connection.
        
        Args:
            db_type: Database type to test
            config: Database configuration
            
        Returns:
            True if connection successful, False otherwise
        """
        try:
            manager = cls.create_manager(db_type, config)
            with manager:
                return True
        except Exception:
            return False