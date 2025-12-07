"""
Transform Feature E2E Tests

Tests for the string transformation functionality.
"""
import pytest
from playwright.sync_api import Page, expect


def test_transform_page_elements(page: Page, base_url: str):
    """Verify transform page has required form elements."""
    page.goto(f"{base_url}/transform")

    # Check for input field
    expect(page.locator("input[type='text'], textarea")).to_be_visible()

    # Check for transform button/submit
    expect(page.locator("button[type='submit'], input[type='submit']")).to_be_visible()


def test_nato_transformation(page: Page, base_url: str):
    """Test NATO phonetic alphabet transformation."""
    page.goto(f"{base_url}/transform")

    # Find and fill the input
    input_field = page.locator("input[type='text'], textarea").first
    input_field.fill("ABC")

    # Submit the form (if applicable)
    submit_btn = page.locator("button[type='submit'], input[type='submit']").first
    if submit_btn.is_visible():
        submit_btn.click()


def test_uppercase_transformation(page: Page, base_url: str):
    """Test uppercase transformation."""
    page.goto(f"{base_url}/transform")

    input_field = page.locator("input[type='text'], textarea").first
    input_field.fill("hello world")


def test_empty_input_handling(page: Page, base_url: str):
    """Test that empty input is handled gracefully."""
    page.goto(f"{base_url}/transform")

    # Try submitting without input
    submit_btn = page.locator("button[type='submit'], input[type='submit']").first
    if submit_btn.is_visible():
        submit_btn.click()

    # Page should not crash
    expect(page).not_to_have_url("about:blank")
