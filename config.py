#!/usr/bin/env python3
"""
Configuration management for the Python Tutorial application.
"""

import os
from typing import Dict, Any


class Config:
    """Base configuration class."""
    
    # Flask configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
    DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() in ['true', '1', 'yes']
    
    # Database configuration
    DATABASE_TYPE = os.environ.get('DATABASE_TYPE', 'sqlite').lower()
    
    # Application settings
    APP_NAME = 'Python Tutorial'
    APP_VERSION = '1.0.0'
    
    @classmethod
    def get_database_config(cls) -> Dict[str, Any]:
        """Get database configuration based on DATABASE_TYPE."""
        db_type = cls.DATABASE_TYPE
        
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
            raise ValueError(f"Unsupported database type: {db_type}")


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    FLASK_ENV = 'production'
    
    # Override with more secure defaults for production
    SECRET_KEY = os.environ.get('SECRET_KEY') or None
    
    def __init__(self):
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY must be set in production environment")


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    DEBUG = True
    DATABASE_TYPE = 'sqlite'
    
    @classmethod
    def get_database_config(cls) -> Dict[str, Any]:
        """Use in-memory SQLite for testing."""
        return {'database': ':memory:'}


# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}