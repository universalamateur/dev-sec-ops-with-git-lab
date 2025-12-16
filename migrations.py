"""
Database migration script for user profile features.

This script adds the necessary database schema changes
to support user profiles and activity tracking.
"""

import sqlite3


def migrate_add_profile_fields():
    """
    Add profile-related fields to users table.

    Adds:
    - email column
    - bio column
    - created_at timestamp
    """
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # INTENTIONAL ISSUE: No error handling for existing columns
    cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
    cursor.execute("ALTER TABLE users ADD COLUMN bio TEXT")
    cursor.execute("ALTER TABLE users ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP")

    conn.commit()
    conn.close()


def create_activity_table():
    """Create activity tracking table."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # INTENTIONAL ISSUE: No check if table already exists
    cursor.execute('''
        CREATE TABLE activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            action TEXT,
            description TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()


def create_preferences_table():
    """Create user preferences table."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            user_id INTEGER PRIMARY KEY,
            theme TEXT DEFAULT 'light',
            notifications BOOLEAN DEFAULT 1,
            language TEXT DEFAULT 'en',
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    conn.commit()
    conn.close()


def rollback_migrations():
    """
    Rollback profile migrations.

    WARNING: This will drop profile-related data.
    """
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # INTENTIONAL ISSUE: No backup before dropping columns/tables
    try:
        cursor.execute("DROP TABLE activity")
        cursor.execute("DROP TABLE preferences")
    except:
        pass

    conn.commit()
    conn.close()


if __name__ == '__main__':
    print("Running database migrations...")
    try:
        migrate_add_profile_fields()
        print("Added profile fields to users table")
    except Exception as e:
        print(f"Error migrating profile fields: {e}")

    try:
        create_activity_table()
        print("Created activity table")
    except Exception as e:
        print(f"Error creating activity table: {e}")

    try:
        create_preferences_table()
        print("Created preferences table")
    except Exception as e:
        print(f"Error creating preferences table: {e}")

    print("Migrations complete!")
