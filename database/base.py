#!/usr/bin/env python3
"""
Base database manager class providing common interface for all database backends.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import hashlib
import secrets
import re


class DatabaseManager(ABC):
    """Abstract base class for database managers."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize database manager with configuration."""
        self.config = config
        self._connection = None
    
    @abstractmethod
    def connect(self):
        """Establish database connection."""
        pass
    
    @abstractmethod
    def disconnect(self):
        """Close database connection."""
        pass
    
    @abstractmethod
    def init_db(self):
        """Initialize database tables."""
        pass
    
    @abstractmethod
    def add_subscriber(self, email: str) -> Optional[str]:
        """Add a new subscriber and return access token."""
        pass
    
    @abstractmethod
    def verify_access_token(self, token: str) -> Optional[str]:
        """Verify access token and return associated email."""
        pass
    
    @abstractmethod
    def get_subscriber_count(self) -> int:
        """Get total number of active subscribers."""
        pass
    
    @abstractmethod
    def deactivate_subscriber(self, email: str) -> bool:
        """Deactivate a subscriber account."""
        pass
    
    # Common utility methods
    def is_valid_email(self, email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def generate_access_token(self, email: str) -> str:
        """Generate a unique access token for the subscriber."""
        return hashlib.sha256(f"{email}{secrets.token_hex(16)}".encode()).hexdigest()[:32]
    
    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()