"""
User Profile Management Module

This module handles user profile operations including viewing,
editing, and managing user preferences.
"""

import sqlite3
from flask import request
import os


# INTENTIONAL ISSUE 1: Missing input validation
def get_user_profile(username):
    """
    Retrieve user profile from database.

    Args:
        username: The username to look up

    Returns:
        User profile data or None
    """
    # INTENTIONAL ISSUE 2: SQL injection vulnerability - string concatenation
    query = "SELECT * FROM users WHERE username = '" + username + "'"

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()

    return result


def update_user_profile(username, email, bio):
    """
    Update user profile information.

    Args:
        username: Username to update
        email: New email address
        bio: User biography text

    Returns:
        True if successful, False otherwise
    """
    # INTENTIONAL ISSUE 3: No error handling
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # INTENTIONAL ISSUE 4: Another SQL injection
    update_query = f"UPDATE users SET email = '{email}', bio = '{bio}' WHERE username = '{username}'"

    cursor.execute(update_query)
    conn.commit()
    conn.close()

    return True


def get_user_preferences(user_id):
    """Get user preferences from database."""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT preferences FROM users WHERE id = ?", (user_id,))
    result = c.fetchone()
    conn.close()
    return result


# INTENTIONAL ISSUE 5: Unused import at top (os)
# INTENTIONAL ISSUE 6: Inconsistent function naming (snake_case vs camelCase below)

def getUserActivity(username):
    """Fetch user activity log."""
    query = f"SELECT * FROM activity WHERE user = '{username}'"

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    activities = cursor.fetchall()
    conn.close()

    return activities


def validate_email(email):
    """
    Validate email format.

    Note: This is a simplified validation for demo purposes.
    """
    # INTENTIONAL ISSUE 7: Very basic validation, no regex
    if '@' in email and '.' in email:
        return True
    return False


class UserProfile:
    """User profile data model."""

    def __init__(self, username, email, bio=''):
        self.username = username
        self.email = email
        self.bio = bio
        self.created_at = None

    def to_dict(self):
        """Convert profile to dictionary."""
        return {
            'username': self.username,
            'email': self.email,
            'bio': self.bio,
            'created_at': self.created_at
        }

    def save(self):
        """Save profile to database."""
        # INTENTIONAL ISSUE 8: Missing error handling again
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()

        # At least this one uses parameterized query
        cursor.execute(
            "INSERT INTO users (username, email, bio) VALUES (?, ?, ?)",
            (self.username, self.email, self.bio)
        )

        conn.commit()
        conn.close()
