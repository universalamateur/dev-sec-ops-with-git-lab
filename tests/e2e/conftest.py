"""
Playwright E2E Test Configuration

This module provides shared fixtures and configuration for Playwright browser tests.
"""
import os
import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def base_url():
    """Get the base URL for the application under test."""
    return os.environ.get("BASE_URL", "http://localhost:5000")


@pytest.fixture
def page_with_base_url(page: Page, base_url: str):
    """Provide a page with the base URL pre-configured."""
    page.goto(base_url)
    return page
