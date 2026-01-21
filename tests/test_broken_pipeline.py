"""
Intentionally Broken Test for Pipeline Demo

This test is DESIGNED TO FAIL to demonstrate GitLab Duo's
Root Cause Analysis and "Fix Pipeline" capabilities.

DO NOT FIX - This failure is intentional for demo purposes.
"""

import pytest


class TestBrokenPipeline:
    """Test class with intentional failures for RCA demo."""

    def test_division_by_zero(self):
        """This test will fail with a division error."""
        numerator = 100
        denominator = 0  # INTENTIONAL: Division by zero
        result = numerator / denominator
        assert result == 0

    def test_key_error(self):
        """This test will fail with a key error."""
        data = {"name": "test", "value": 123}
        # INTENTIONAL: Key does not exist
        result = data["nonexistent_key"]
        assert result is not None

    def test_attribute_error(self):
        """This test will fail with an attribute error."""
        obj = None
        # INTENTIONAL: None has no attribute 'process'
        result = obj.process()
        assert result == "processed"
