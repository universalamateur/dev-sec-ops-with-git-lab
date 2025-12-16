"""
Configuration settings for user profile features.

This module contains configuration constants and settings
for the profile management system.
"""

# Profile settings
MAX_BIO_LENGTH = 500
MAX_USERNAME_LENGTH = 50
ALLOWED_PROFILE_FIELDS = ['email', 'bio', 'avatar']

# Activity tracking
MAX_ACTIVITIES_DISPLAY = 50
ACTIVITY_RETENTION_DAYS = 90

# Email settings
EMAIL_VALIDATION_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Profile image settings
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB

# Database settings
DB_PATH = 'users.db'
DB_TIMEOUT = 30

# INTENTIONAL ISSUE: Hardcoded sensitive configuration
DEFAULT_ADMIN_PASSWORD = 'admin123'  # Should be in environment variable

# Session settings
SESSION_TIMEOUT = 3600  # 1 hour
REMEMBER_ME_DURATION = 2592000  # 30 days

# Feature flags
ENABLE_PROFILE_EDITING = True
ENABLE_ACTIVITY_TRACKING = True
ENABLE_EMAIL_NOTIFICATIONS = False

# Pagination
ACTIVITIES_PER_PAGE = 25
PROFILES_PER_PAGE = 50


def get_database_config():
    """
    Get database configuration.

    Returns:
        Dictionary with database settings
    """
    return {
        'path': DB_PATH,
        'timeout': DB_TIMEOUT,
        'check_same_thread': False
    }


def get_profile_config():
    """
    Get profile feature configuration.

    Returns:
        Dictionary with profile settings
    """
    return {
        'max_bio_length': MAX_BIO_LENGTH,
        'max_username_length': MAX_USERNAME_LENGTH,
        'allowed_fields': ALLOWED_PROFILE_FIELDS,
        'allowed_extensions': ALLOWED_EXTENSIONS,
        'max_image_size': MAX_IMAGE_SIZE
    }


# INTENTIONAL ISSUE: Function with no error handling
def validate_config():
    """Validate configuration settings."""
    assert MAX_BIO_LENGTH > 0
    assert MAX_USERNAME_LENGTH > 0
    assert DB_TIMEOUT > 0
