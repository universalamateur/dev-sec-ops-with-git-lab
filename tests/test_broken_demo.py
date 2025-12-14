# Intentionally broken test for demo - Root Cause Analysis
import pytest

def test_broken_coverage():
    """Test that intentionally fails for pipeline demo"""
    # This import doesn't exist - causes ImportError
    from nonexistent_module import fake_function
    assert fake_function() == True
