"""
Tests for user profile functionality.

This module tests the profile management features including
viewing, editing, and user activity tracking.
"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from profile import (
    get_user_profile,
    update_user_profile,
    get_user_preferences,
    getUserActivity,
    validate_email,
    UserProfile
)


class TestGetUserProfile:
    """Tests for get_user_profile function."""

    @patch('profile.sqlite3.connect')
    def test_get_user_profile_success(self, mock_connect):
        """Test successful user profile retrieval."""
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = (1, 'testuser', 'test@example.com', 'Test bio')
        mock_connect.return_value.cursor.return_value = mock_cursor

        result = get_user_profile('testuser')

        assert result is not None
        assert result[1] == 'testuser'
        assert result[2] == 'test@example.com'

    @patch('profile.sqlite3.connect')
    def test_get_user_profile_not_found(self, mock_connect):
        """Test profile retrieval for non-existent user."""
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = None
        mock_connect.return_value.cursor.return_value = mock_cursor

        result = get_user_profile('nonexistent')

        assert result is None


class TestUpdateUserProfile:
    """Tests for update_user_profile function."""

    @patch('profile.sqlite3.connect')
    def test_update_profile_success(self, mock_connect):
        """Test successful profile update."""
        mock_cursor = MagicMock()
        mock_connect.return_value.cursor.return_value = mock_cursor

        result = update_user_profile('testuser', 'new@example.com', 'New bio')

        assert result is True
        mock_cursor.execute.assert_called_once()


class TestGetUserActivity:
    """Tests for getUserActivity function."""

    @patch('profile.sqlite3.connect')
    def test_get_user_activity(self, mock_connect):
        """Test fetching user activity."""
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [
            (1, 'testuser', 'Logged in', '2024-01-01'),
            (2, 'testuser', 'Updated profile', '2024-01-02')
        ]
        mock_connect.return_value.cursor.return_value = mock_cursor

        result = getUserActivity('testuser')

        assert len(result) == 2
        assert result[0][1] == 'testuser'


class TestEmailValidation:
    """Tests for email validation."""

    def test_validate_email_valid(self):
        """Test validation of valid email addresses."""
        assert validate_email('user@example.com') is True
        assert validate_email('test.user@domain.co.uk') is True

    def test_validate_email_invalid(self):
        """Test validation of invalid email addresses."""
        assert validate_email('notanemail') is False
        assert validate_email('missing@domain') is False
        assert validate_email('no-at-sign.com') is False


class TestUserProfileClass:
    """Tests for UserProfile class."""

    def test_user_profile_init(self):
        """Test UserProfile initialization."""
        profile = UserProfile('testuser', 'test@example.com', 'Test bio')

        assert profile.username == 'testuser'
        assert profile.email == 'test@example.com'
        assert profile.bio == 'Test bio'

    def test_to_dict(self):
        """Test converting profile to dictionary."""
        profile = UserProfile('testuser', 'test@example.com', 'Bio')
        result = profile.to_dict()

        assert result['username'] == 'testuser'
        assert result['email'] == 'test@example.com'
        assert 'bio' in result

    @patch('profile.sqlite3.connect')
    def test_save_profile(self, mock_connect):
        """Test saving profile to database."""
        mock_cursor = MagicMock()
        mock_connect.return_value.cursor.return_value = mock_cursor

        profile = UserProfile('newuser', 'new@example.com')
        profile.save()

        mock_cursor.execute.assert_called_once()


class TestGetUserPreferences:
    """Tests for get_user_preferences function."""

    @patch('profile.sqlite3.connect')
    def test_get_preferences(self, mock_connect):
        """Test fetching user preferences."""
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = ('{"theme": "dark"}',)
        mock_connect.return_value.cursor.return_value = mock_cursor

        result = get_user_preferences(1)

        assert result is not None
