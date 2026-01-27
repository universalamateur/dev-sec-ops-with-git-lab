"""
This module tests the transformation functionality of the application.

It focuses on:
1. Testing each transformation type (NATO phonetic, uppercase, hash)
2. Testing the input validation function
3. Testing the caching mechanism
"""
import pytest
from app import app, validate_input, convert_to_nato
from hashlib import sha256

@pytest.fixture
def client():
    """
    Create a test client fixture for Flask app testing.
    
    This fixture sets up a test client with TESTING configuration enabled,
    which prevents exceptions from propagating outside of route handlers
    and makes the test client work without a running server.
    
    Returns:
        Flask test client instance
    """
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_transform_page_load(client):
    """
    Test that the transform page loads correctly.
    
    Verifies that:
    1. The page returns a 200 status code
    2. The page title is displayed
    3. The input form prompt is displayed
    
    Args:
        client: Flask test client
    """
    response = client.get('/transform')
    assert response.status_code == 200
    assert b'String Transformer' in response.data
    assert b'Enter your text' in response.data

def test_nato_transformation(client):
    """
    Test NATO phonetic alphabet transformation.
    
    Sends a POST request to the transform endpoint with the 'nato' transformation
    type and verifies the correct NATO phonetic representation is returned.
    
    Args:
        client: Flask test client
    """
    response = client.post('/transform', data={
        'input_string': 'Hello',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data

def test_nato_echo_route(client):
    """
    Test the consolidated NATO echo route.
    
    Verifies that the /nato-echo route works with URL parameters.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/hello')
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data

def test_uppercase_transformation(client):
    """
    Test uppercase with underscore transformation.
    
    Sends a POST request to the transform endpoint with the 'uppercase' transformation
    type and verifies the string is converted to uppercase with spaces replaced by
    underscores.
    
    Args:
        client: Flask test client
    """
    response = client.post('/transform', data={
        'input_string': 'hello world',
        'transform_type': 'uppercase'
    })
    assert response.status_code == 200
    assert b'HELLO_WORLD' in response.data

def test_hash_transformation(client):
    """
    Test SHA-256 hash transformation.
    
    Manually calculates the expected SHA-256 hash and compares it with
    the result returned by the application.
    
    Args:
        client: Flask test client
    """
    test_string = 'hello'
    # Independently calculate the expected hash
    expected_hash = sha256(test_string.encode('utf-8')).hexdigest()
    
    # Send the request to the application
    response = client.post('/transform', data={
        'input_string': test_string,
        'transform_type': 'hash'
    })
    
    # Verify the result
    assert response.status_code == 200
    assert expected_hash.encode() in response.data

def test_validate_input_function():
    """
    Test the input validation function directly.
    
    This tests the simplified validate_input function:
    1. Valid input returns True
    2. Empty input returns False
    3. Too long input returns False
    
    The function is tested directly without going through the Flask route.
    """
    # Valid input - any characters now allowed
    assert validate_input("Hello World")[0] is True
    
    # Empty input
    assert validate_input("")[0] is False
    
    # Too long input (over 1000 characters)
    assert validate_input("a" * 1001)[0] is False

def test_session_caching_mechanism(client):
    """
    Test the session-based transformation caching mechanism.
    
    This test verifies that transformations are stored in the session
    after being processed through the /transform route.
    """
    # Perform a transformation
    response = client.post('/transform', data={
        'input_string': 'hello',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    
    # Check that the cached transformations route shows our result
    cache_response = client.get('/cached-transformations')
    assert b'hello_nato' in cache_response.data

def test_convert_to_nato_function():
    """
    Test the convert_to_nato utility function directly.
    
    This tests the consolidated NATO conversion function:
    1. Normal conversion works correctly
    2. Content filtering for certain inputs
    3. Empty input handling
    """
    # Normal conversion
    result = convert_to_nato("hello")
    assert "Hotel Echo Lima Lima Oscar" in result
    
    # Content filtering
    assert "No output will be generated" in convert_to_nato("HH")
    assert "No output will be generated" in convert_to_nato("ACAB")
    
    # Empty input
    assert "Error: Input string is empty" in convert_to_nato("")


# =============================================================================
# Batch Transform Tests (SCRUM-15)
# =============================================================================

def test_batch_transform_page_load(client):
    """
    Test that the batch transform page loads correctly.
    
    Verifies that:
    1. The page returns a 200 status code
    2. The page title is displayed
    3. The batch input textarea prompt is displayed
    """
    response = client.get('/batch-transform')
    assert response.status_code == 200
    assert b'Batch Transformer' in response.data
    assert b'one item per line' in response.data


def test_batch_transform_nato(client):
    """
    Test batch NATO transformation with multiple inputs.
    
    Sends multiple lines and verifies each is transformed correctly.
    """
    response = client.post('/batch-transform', data={
        'batch_input': 'Hello\nWorld\nTest',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data
    assert b'Whiskey Oscar Romeo Lima Delta' in response.data
    assert b'Tango Echo Sierra Tango' in response.data


def test_batch_transform_uppercase(client):
    """
    Test batch uppercase transformation.
    """
    response = client.post('/batch-transform', data={
        'batch_input': 'hello world\nfoo bar',
        'transform_type': 'uppercase'
    })
    assert response.status_code == 200
    assert b'HELLO_WORLD' in response.data
    assert b'FOO_BAR' in response.data


def test_batch_transform_hash(client):
    """
    Test batch hash transformation.
    """
    from hashlib import sha256
    expected_hash = sha256('test'.encode()).hexdigest()
    
    response = client.post('/batch-transform', data={
        'batch_input': 'test',
        'transform_type': 'hash'
    })
    assert response.status_code == 200
    assert expected_hash.encode() in response.data


def test_batch_transform_empty_input(client):
    """
    Test batch transform with empty input shows error.
    """
    response = client.post('/batch-transform', data={
        'batch_input': '',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'at least one line' in response.data


def test_batch_transform_too_many_lines(client):
    """
    Test batch transform rejects more than 50 lines.
    """
    lines = '\n'.join([f'line{i}' for i in range(51)])
    response = client.post('/batch-transform', data={
        'batch_input': lines,
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'Maximum 50 lines' in response.data


def test_batch_transform_filters_empty_lines(client):
    """
    Test that empty lines in batch input are filtered out.
    """
    response = client.post('/batch-transform', data={
        'batch_input': 'Hello\n\n\nWorld\n',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    # Should process only 2 items (Hello and World)
    assert b'2 items' in response.data

