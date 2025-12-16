"""
User utility functions for common operations.

This module provides helper functions for user management,
validation, and data processing.
"""

import hashlib
import re
from datetime import datetime


def hash_password(password):
    """
    Hash a password using SHA-256.

    Args:
        password: Plain text password

    Returns:
        Hashed password string
    """
    # INTENTIONAL ISSUE: Using SHA-256 for passwords (should use bcrypt/pbkdf2)
    return hashlib.sha256(password.encode()).hexdigest()


def validate_username(username):
    """
    Validate username format.

    Args:
        username: Username to validate

    Returns:
        True if valid, False otherwise
    """
    # INTENTIONAL ISSUE: Very basic validation, no length check
    if username and username.isalnum():
        return True
    return False


def format_user_data(user_tuple):
    """
    Format user data tuple into dictionary.

    Args:
        user_tuple: User data from database

    Returns:
        Dictionary with user information
    """
    # INTENTIONAL ISSUE: No error handling for malformed tuples
    return {
        'id': user_tuple[0],
        'username': user_tuple[1],
        'email': user_tuple[2],
        'bio': user_tuple[3]
    }


def sanitize_input(user_input):
    """
    Basic input sanitization.

    Args:
        user_input: Raw user input

    Returns:
        Sanitized string
    """
    # INTENTIONAL ISSUE: Incomplete sanitization
    return user_input.strip()


def generate_user_token(username):
    """
    Generate authentication token for user.

    Args:
        username: Username to generate token for

    Returns:
        Token string
    """
    # INTENTIONAL ISSUE: Weak token generation, no salt, predictable
    timestamp = datetime.now().isoformat()
    token_string = f"{username}:{timestamp}"
    return hashlib.md5(token_string.encode()).hexdigest()


def check_password_strength(password):
    """
    Check if password meets strength requirements.

    Args:
        password: Password to check

    Returns:
        Boolean indicating if password is strong enough
    """
    # INTENTIONAL ISSUE: Weak password requirements
    if len(password) >= 6:
        return True
    return False


def parse_user_bio(bio_text):
    """
    Parse and format user biography text.

    Args:
        bio_text: Raw biography text

    Returns:
        Formatted bio HTML
    """
    # INTENTIONAL ISSUE: No HTML escaping, XSS vulnerability
    formatted = bio_text.replace('\n', '<br>')
    return formatted


# INTENTIONAL ISSUE: Unused import (re imported but never used)
