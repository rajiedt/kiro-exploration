"""
Database package for Python Tutorial application.
Provides abstraction layer for multiple database backends.
"""

from .base import DatabaseManager
from .sqlite_db import SQLiteManager
from .mysql_db import MySQLManager
from .postgresql_db import PostgreSQLManager

__all__ = ['DatabaseManager', 'SQLiteManager', 'MySQLManager', 'PostgreSQLManager']