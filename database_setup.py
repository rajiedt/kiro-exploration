#!/usr/bin/env python3
"""
Database setup and migration utility.
Helps set up different database backends and migrate data between them.
"""

import os
import sys
import argparse
from typing import Dict, Any

from database.factory import DatabaseFactory
from config import config


def setup_database(db_type: str, config_dict: Dict[str, Any] = None):
    """Set up database tables for the specified database type."""
    print(f"Setting up {db_type} database...")
    
    try:
        manager = DatabaseFactory.create_manager(db_type, config_dict)
        
        # For MySQL and PostgreSQL, create database if it doesn't exist
        if db_type in ['mysql', 'postgresql', 'postgres']:
            if hasattr(manager, 'create_database'):
                print(f"Creating database if it doesn't exist...")
                manager.create_database()
        
        # Initialize tables
        with manager:
            manager.init_db()
            print(f"✅ {db_type} database setup completed successfully!")
            
        return True
        
    except ImportError as e:
        print(f"❌ Error: {e}")
        print(f"Please install the required database driver for {db_type}")
        return False
    except Exception as e:
        print(f"❌ Error setting up {db_type} database: {e}")
        return False


def migrate_data(source_type: str, target_type: str, 
                source_config: Dict[str, Any] = None, 
                target_config: Dict[str, Any] = None):
    """Migrate data from source database to target database."""
    print(f"Migrating data from {source_type} to {target_type}...")
    
    try:
        # Create managers
        source_manager = DatabaseFactory.create_manager(source_type, source_config)
        target_manager = DatabaseFactory.create_manager(target_type, target_config)
        
        # Set up target database
        if target_type in ['mysql', 'postgresql', 'postgres']:
            if hasattr(target_manager, 'create_database'):
                target_manager.create_database()
        
        with target_manager:
            target_manager.init_db()
        
        # Migrate data
        with source_manager:
            subscribers = source_manager.get_all_subscribers()
            
        print(f"Found {len(subscribers)} subscribers to migrate...")
        
        migrated_count = 0
        with target_manager:
            for subscriber in subscribers:
                try:
                    # Add subscriber to target database
                    # Note: This will generate new access tokens
                    token = target_manager.add_subscriber(subscriber['email'])
                    if token:
                        migrated_count += 1
                        
                        # If subscriber was inactive, deactivate in target
                        if not subscriber.get('is_active', True):
                            target_manager.deactivate_subscriber(subscriber['email'])
                            
                except Exception as e:
                    print(f"Warning: Failed to migrate {subscriber['email']}: {e}")
        
        print(f"✅ Successfully migrated {migrated_count} subscribers!")
        print("⚠️  Note: New access tokens were generated for all subscribers.")
        return True
        
    except Exception as e:
        print(f"❌ Error during migration: {e}")
        return False


def test_connection(db_type: str, config_dict: Dict[str, Any] = None):
    """Test database connection."""
    print(f"Testing {db_type} connection...")
    
    try:
        manager = DatabaseFactory.create_manager(db_type, config_dict)
        with manager:
            count = manager.get_subscriber_count()
            print(f"✅ Connection successful! Found {count} active subscribers.")
        return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False


def interactive_setup():
    """Interactive database setup."""
    print("🐍 Python Tutorial Database Setup")
    print("=" * 40)
    
    # Show supported databases
    supported = DatabaseFactory.get_supported_databases()
    print(f"Supported databases: {', '.join(supported)}")
    
    # Get database type
    while True:
        db_type = input(f"\nSelect database type ({'/'.join(supported)}): ").lower().strip()
        if db_type in supported:
            break
        print("Invalid database type. Please try again.")
    
    # Get configuration
    config_dict = {}
    
    if db_type == 'sqlite':
        db_file = input("SQLite database file (default: subscribers.db): ").strip()
        config_dict['database'] = db_file or 'subscribers.db'
        
    elif db_type == 'mysql':
        config_dict['host'] = input("MySQL host (default: localhost): ").strip() or 'localhost'
        config_dict['port'] = int(input("MySQL port (default: 3306): ").strip() or 3306)
        config_dict['database'] = input("Database name (default: python_tutorial): ").strip() or 'python_tutorial'
        config_dict['user'] = input("MySQL user (default: root): ").strip() or 'root'
        config_dict['password'] = input("MySQL password: ").strip()
        
    elif db_type in ['postgresql', 'postgres']:
        config_dict['host'] = input("PostgreSQL host (default: localhost): ").strip() or 'localhost'
        config_dict['port'] = int(input("PostgreSQL port (default: 5432): ").strip() or 5432)
        config_dict['database'] = input("Database name (default: python_tutorial): ").strip() or 'python_tutorial'
        config_dict['user'] = input("PostgreSQL user (default: postgres): ").strip() or 'postgres'
        config_dict['password'] = input("PostgreSQL password: ").strip()
    
    # Test connection
    if test_connection(db_type, config_dict):
        # Set up database
        if setup_database(db_type, config_dict):
            print(f"\n✅ Database setup completed!")
            print(f"To use this database, set the following environment variables:")
            print(f"DATABASE_TYPE={db_type}")
            
            if db_type == 'sqlite':
                print(f"SQLITE_DATABASE={config_dict['database']}")
            elif db_type == 'mysql':
                print(f"MYSQL_HOST={config_dict['host']}")
                print(f"MYSQL_PORT={config_dict['port']}")
                print(f"MYSQL_DATABASE={config_dict['database']}")
                print(f"MYSQL_USER={config_dict['user']}")
                print(f"MYSQL_PASSWORD={config_dict['password']}")
            elif db_type in ['postgresql', 'postgres']:
                print(f"POSTGRES_HOST={config_dict['host']}")
                print(f"POSTGRES_PORT={config_dict['port']}")
                print(f"POSTGRES_DATABASE={config_dict['database']}")
                print(f"POSTGRES_USER={config_dict['user']}")
                print(f"POSTGRES_PASSWORD={config_dict['password']}")


def main():
    """Main function with command line interface."""
    parser = argparse.ArgumentParser(description='Database setup and migration utility')
    parser.add_argument('--setup', choices=['sqlite', 'mysql', 'postgresql'], 
                       help='Set up database tables')
    parser.add_argument('--test', choices=['sqlite', 'mysql', 'postgresql'], 
                       help='Test database connection')
    parser.add_argument('--migrate', nargs=2, metavar=('SOURCE', 'TARGET'),
                       help='Migrate data from source to target database')
    parser.add_argument('--interactive', action='store_true',
                       help='Run interactive setup')
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_setup()
    elif args.setup:
        setup_database(args.setup)
    elif args.test:
        test_connection(args.test)
    elif args.migrate:
        source, target = args.migrate
        migrate_data(source, target)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()