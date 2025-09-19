#!/usr/bin/env python3
"""
Database repair script for the Python Tutorial application.
This script will fix common database issues and ensure proper initialization.
"""

import sqlite3
import os
import sys

def check_database():
    """Check if database exists and has proper structure."""
    print("🔍 Checking database status...")
    
    if not os.path.exists('subscribers.db'):
        print("❌ Database file 'subscribers.db' not found.")
        return False
    
    try:
        conn = sqlite3.connect('subscribers.db')
        cursor = conn.cursor()
        
        # Check if subscribers table exists
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='subscribers'
        """)
        
        if not cursor.fetchone():
            print("❌ Table 'subscribers' not found in database.")
            conn.close()
            return False
        
        # Check table structure
        cursor.execute("PRAGMA table_info(subscribers)")
        columns = cursor.fetchall()
        
        expected_columns = ['id', 'email', 'access_token', 'subscribed_at', 'is_active']
        actual_columns = [col[1] for col in columns]
        
        missing_columns = set(expected_columns) - set(actual_columns)
        if missing_columns:
            print(f"❌ Missing columns in subscribers table: {missing_columns}")
            conn.close()
            return False
        
        # Check if we can query the table
        cursor.execute("SELECT COUNT(*) FROM subscribers")
        count = cursor.fetchone()[0]
        
        print(f"✅ Database is healthy! Found {count} subscribers.")
        conn.close()
        return True
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
        return False

def backup_database():
    """Create a backup of the existing database."""
    if os.path.exists('subscribers.db'):
        import shutil
        from datetime import datetime
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f'subscribers_backup_{timestamp}.db'
        
        try:
            shutil.copy2('subscribers.db', backup_name)
            print(f"✅ Database backed up to: {backup_name}")
            return backup_name
        except Exception as e:
            print(f"❌ Backup failed: {e}")
            return None
    return None

def repair_database():
    """Repair or recreate the database."""
    print("🔧 Repairing database...")
    
    # Backup existing database if it exists
    backup_file = backup_database()
    
    try:
        # Remove corrupted database
        if os.path.exists('subscribers.db'):
            os.remove('subscribers.db')
            print("🗑️  Removed corrupted database file.")
        
        # Create new database
        conn = sqlite3.connect('subscribers.db')
        cursor = conn.cursor()
        
        # Create subscribers table
        cursor.execute('''
            CREATE TABLE subscribers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                access_token TEXT UNIQUE NOT NULL,
                subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        
        # Create indexes
        cursor.execute('''
            CREATE INDEX idx_email ON subscribers(email)
        ''')
        
        cursor.execute('''
            CREATE INDEX idx_access_token ON subscribers(access_token)
        ''')
        
        conn.commit()
        conn.close()
        
        print("✅ Database repaired successfully!")
        
        # Try to restore data from backup if it exists and was healthy
        if backup_file and restore_from_backup(backup_file):
            print("✅ Data restored from backup!")
        
        return True
        
    except Exception as e:
        print(f"❌ Repair failed: {e}")
        return False

def restore_from_backup(backup_file):
    """Try to restore data from backup file."""
    try:
        print(f"🔄 Attempting to restore data from {backup_file}...")
        
        # Connect to backup database
        backup_conn = sqlite3.connect(backup_file)
        backup_cursor = backup_conn.cursor()
        
        # Check if backup has subscribers table
        backup_cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='subscribers'
        """)
        
        if not backup_cursor.fetchone():
            print("❌ Backup file doesn't contain subscribers table.")
            backup_conn.close()
            return False
        
        # Get all subscribers from backup
        backup_cursor.execute("""
            SELECT email, access_token, subscribed_at, is_active 
            FROM subscribers
        """)
        subscribers = backup_cursor.fetchall()
        backup_conn.close()
        
        if not subscribers:
            print("ℹ️  No subscribers found in backup.")
            return True
        
        # Insert into new database
        conn = sqlite3.connect('subscribers.db')
        cursor = conn.cursor()
        
        for subscriber in subscribers:
            cursor.execute("""
                INSERT INTO subscribers (email, access_token, subscribed_at, is_active)
                VALUES (?, ?, ?, ?)
            """, subscriber)
        
        conn.commit()
        conn.close()
        
        print(f"✅ Restored {len(subscribers)} subscribers from backup.")
        return True
        
    except Exception as e:
        print(f"❌ Restore failed: {e}")
        return False

def main():
    """Main repair function."""
    print("🐍 Python Tutorial Database Repair Tool")
    print("=" * 40)
    
    if check_database():
        print("✅ Database is healthy! No repair needed.")
        return True
    
    print("\n🔧 Database needs repair.")
    
    # Ask for confirmation
    response = input("Do you want to repair the database? (y/N): ").lower().strip()
    
    if response not in ['y', 'yes']:
        print("❌ Repair cancelled.")
        return False
    
    if repair_database():
        print("\n✅ Database repair completed!")
        print("You can now run the application with: python app.py")
        return True
    else:
        print("\n❌ Database repair failed!")
        print("Please check the error messages above and try again.")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)