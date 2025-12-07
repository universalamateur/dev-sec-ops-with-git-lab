"""
Smoke Tests - Critical Path Validation

These tests verify the most critical user flows work correctly.
Run with: pytest tests/e2e/ -m smoke
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_homepage_loads(page: Page, base_url: str):
    """Verify the homepage loads successfully."""
    page.goto(base_url)
    expect(page).to_have_title("DevSecOps Demo")


@pytest.mark.smoke
def test_navigation_links_visible(page: Page, base_url: str):
    """Verify main navigation links are present."""
    page.goto(base_url)
    expect(page.locator("nav")).to_be_visible()


@pytest.mark.smoke
def test_transform_page_accessible(page: Page, base_url: str):
    """Verify the transform page is accessible."""
    page.goto(f"{base_url}/transform")
    expect(page.locator("h1")).to_contain_text("Transform")


@pytest.mark.smoke
def test_about_page_accessible(page: Page, base_url: str):
    """Verify the about page is accessible."""
    page.goto(f"{base_url}/about")
    expect(page).to_have_url(f"{base_url}/about")


@pytest.mark.smoke
def test_contact_page_accessible(page: Page, base_url: str):
    """Verify the contact page is accessible."""
    page.goto(f"{base_url}/contact")
    expect(page).to_have_url(f"{base_url}/contact")
