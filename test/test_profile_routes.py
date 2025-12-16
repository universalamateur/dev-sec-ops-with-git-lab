"""
Tests for profile-related Flask routes.

This module tests the web endpoints for profile viewing,
editing, and dashboard functionality.
"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
def client():
    """Create test client for Flask app."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestProfileRoutes:
    """Tests for profile view routes."""

    @patch('app.get_user_profile')
    @patch('app.render_template')
    def test_view_profile_success(self, mock_render, mock_get_profile, client):
        """Test viewing an existing user profile."""
        mock_get_profile.return_value = (1, 'testuser', 'test@example.com', 'Bio')
        mock_render.return_value = 'Profile page'

        response = client.get('/profile/testuser')

        assert response.status_code == 200
        mock_get_profile.assert_called_with('testuser')

    @patch('app.get_user_profile')
    def test_view_profile_not_found(self, mock_get_profile, client):
        """Test viewing non-existent user profile."""
        mock_get_profile.return_value = None

        response = client.get('/profile/nonexistent')

        assert response.status_code == 404
        assert b'User not found' in response.data


class TestEditProfileRoutes:
    """Tests for profile editing routes."""

    @patch('app.get_user_profile')
    @patch('app.render_template')
    def test_edit_profile_get(self, mock_render, mock_get_profile, client):
        """Test GET request to edit profile page."""
        mock_get_profile.return_value = (1, 'testuser', 'test@example.com', 'Bio')
        mock_render.return_value = 'Edit profile page'

        response = client.get('/profile/testuser/edit')

        assert response.status_code == 200
        mock_get_profile.assert_called_with('testuser')

    @patch('app.update_user_profile')
    @patch('app.get_user_profile')
    def test_edit_profile_post(self, mock_get_profile, mock_update, client):
        """Test POST request to update profile."""
        mock_update.return_value = True

        response = client.post('/profile/testuser/edit', data={
            'email': 'updated@example.com',
            'bio': 'Updated bio'
        }, follow_redirects=False)

        assert response.status_code == 302  # Redirect after successful update
        mock_update.assert_called_with('testuser', 'updated@example.com', 'Updated bio')


class TestDashboardRoutes:
    """Tests for dashboard routes."""

    @patch('app.getUserActivity')
    @patch('app.render_template')
    def test_dashboard_with_activities(self, mock_render, mock_get_activity, client):
        """Test dashboard with user activities."""
        mock_get_activity.return_value = [
            (1, 'Login', 'User logged in', '2024-01-01'),
            (2, 'Update', 'Profile updated', '2024-01-02')
        ]
        mock_render.return_value = 'Dashboard page'

        response = client.get('/dashboard?user=testuser')

        assert response.status_code == 200
        mock_get_activity.assert_called_with('testuser')

    @patch('app.getUserActivity')
    @patch('app.render_template')
    def test_dashboard_empty(self, mock_render, mock_get_activity, client):
        """Test dashboard with no activities."""
        mock_get_activity.return_value = []
        mock_render.return_value = 'Dashboard page'

        response = client.get('/dashboard?user=newuser')

        assert response.status_code == 200
