"""
This module tests the basic routing functionality of the application.

It contains tests for all major routes in the application to ensure they:
1. Return the correct HTTP status codes
2. Display the expected content
3. Handle various input formats correctly

Some tests are commented out, indicating they were part of development
but either need additional mocking or represent security vulnerabilities.
"""
import pytest
from app import app

def test_home_page():
    """This is a placeholder test that we will cause to fail."""
    # We will change this to `assert 1 == 0` during the demo
    assert 1 == 0

@pytest.fixture
def client():
    """
    Create a test client fixture for Flask app testing.
    
    This fixture sets up a test client for the Flask application,
    allowing tests to make requests to routes without running the server.
    
    Returns:
        Flask test client instance
    """
    with app.test_client() as client:
        yield client

def test_home_route(client):
    """
    Test the home route returns 200 status code and contains expected content.
    
    Args:
        client: Flask test client
    """
    response = client.get('/')
    assert response.status_code == 200
    assert b'Home Page' in response.data

def test_home_route_method(client):
    """
    Test that the home route only responds to GET requests.
    
    This checks that non-GET methods return the appropriate Method Not Allowed response.
    
    Args:
        client: Flask test client
    """
    response = client.post('/')
    assert response.status_code == 405  # Method Not Allowed

def test_home_page(client):
    """
    Duplicate test for home page content.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Home Page' in rv.data

def test_about_page(client):
    """
    Test the about page route.
    
    Verifies the about page returns a 200 status code and contains
    the expected title.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/about')
    assert rv.status_code == 200
    assert b'About Us' in rv.data

def test_contact_page(client):
    """
    Test the contact page route.
    
    Verifies the contact page returns a 200 status code and contains
    the expected title.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/contact')
    assert rv.status_code == 200
    assert b'Contact Us' in rv.data

def test_hello_world(client):
    """
    Test the hello-world route.
    
    Verifies that the hello-world route returns a 200 status code
    and contains the expected greeting text.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/hello-world')
    assert rv.status_code == 200
    assert b'Hello World!' in rv.data

def test_admin_login_page(client):
    """
    Test the admin login page route.
    
    Verifies that the admin login page returns a 200 status code
    and contains the admin login form.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/admin-login')
    assert rv.status_code == 200
    assert b'Admin Login' in rv.data

def test_admin_dashboard_redirect(client):
    """
    Test that incorrect login credentials don't reveal the admin dashboard.
    
    Since we don't have valid credentials, we expect not to see the admin
    dashboard content after a login attempt.
    
    Args:
        client: Flask test client
    """
    rv = client.post('/admin-login', data=dict(
        username='admin', 
        password='password'
    ), follow_redirects=True)
    assert b'Welcome to the Admin Dashboard!' not in rv.data  # Assuming credentials are not correct

def test_submit_contact_form(client):
    """
    Test the contact form submission.
    
    Verifies that the contact form submission endpoint:
    1. Returns a 200 status code
    2. Returns a confirmation message with the submitted name
    
    Args:
        client: Flask test client
    """
    rv = client.post('/submit-contact-form', data=dict(
        name='Test User', 
        email='test@example.com', 
        message='Hello'
    ), follow_redirects=True)
    assert rv.status_code == 200
    assert b'Thank you Test User' in rv.data

def test_echo_alphabet(client): 
    """
    Test the echo-alphabet route.
    
    Verifies that the echo-alphabet route returns the input
    string in uppercase.
    
    Args:
        client: Flask test client
    """
    rv = client.get('/echo-alphabet/hello') 
    assert rv.status_code == 200 
    assert rv.data == b'HELLO'

def test_single_letter(client):
    """
    Test the NATO echo route with a single letter.
    
    Verifies that the nato-echo route correctly translates
    a single letter to its NATO phonetic alphabet equivalent.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/A')
    assert response.data.decode() == 'Alpha'

def test_multiple_letters(client):
    """
    Test the NATO echo route with multiple letters.
    
    Verifies that the nato-echo route correctly translates
    multiple letters to their NATO phonetic alphabet equivalents.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/HELLO')
    assert response.data.decode() == 'Hotel Echo Lima Lima Oscar'

def test_mixed_case(client):
    """
    Test the NATO echo route with mixed case input.
    
    Verifies that the nato-echo route correctly handles mixed case
    by converting all letters to uppercase before translation.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/HeLLo')
    assert response.data.decode() == 'Hotel Echo Lima Lima Oscar'

def test_numbers_and_symbols(client):
    """
    Test the NATO echo route with non-alphabetic characters.
    
    Verifies that the nato-echo route leaves numbers and symbols
    unchanged, only translating alphabetic characters.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/H3LL0!')
    assert response.data.decode() == 'Hotel 3 Lima Lima 0 !'

# def test_spaces(client):
#     """
#     Test the NATO echo route with spaces in the input.
#     
#     (Commented out - URL encoded spaces may need additional handling)
#     """
#     response = client.get('/nato-echo/SOS%20HELP')
#     assert response.data.decode() == 'Sierra Oscar Sierra Hotel Echo Lima Papa'

def test_empty_string(client):
    """
    Test the NATO echo route with an empty string.

    Verifies that the nato-echo route returns informative HTML
    when given an empty input (for Flask-Frozen static site compatibility).

    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/')
    assert response.status_code == 200
    assert b'NATO Phonetic Alphabet Converter' in response.data
    assert b'Enter text in the URL: /nato-echo/YOUR_TEXT' in response.data

def test_specific_input_hh(client):
    """
    Test the NATO echo route with a specific disallowed input.
    
    The 'HH' input is specifically disallowed due to content
    filtering policies in the application.
    
    Args:
        client: Flask test client
    """
    response = client.get('/nato-echo/HH')
    assert response.data.decode() == 'No output will be generated for this input.'

# Security tests (commented out) and further route tests
"""
The following tests are commented out as they represent security tests
or tests needing additional mocking to work properly in test environment.

These include:
1. Specific content filtering tests (test_specific_input_ah)
2. URL encoding tests (test_url_encoding)
3. Database access tests (test_check_username_*)
4. Path traversal vulnerability tests (test_get_file_path_traversal)
5. XSS vulnerability tests (test_submit_contact_form_xss)
"""


class TestCodeInjectionDemo:
    """Tests for CWE-94: Code Injection vulnerability."""

    def test_eval_expression_route_exists(self, client):
        """Test that the code injection demo route exists and is accessible."""
        response = client.get('/eval-expression')
        assert response.status_code == 200
        assert b'Code Injection' in response.data
        assert b'CWE-94' in response.data

    def test_simple_arithmetic_evaluation(self, client):
        """Test that simple arithmetic expressions work."""
        response = client.post('/eval-expression', data={
            'expression': '2 + 2'
        })
        assert response.status_code == 200
        assert b'4' in response.data

    def test_code_injection_vulnerability_present(self, client):
        """Test that code injection vulnerability is present (for scanning tools to detect)."""
        # Test basic code injection - get current working directory
        response = client.post('/eval-expression', data={
            'expression': "__import__('os').getcwd()"
        })
        assert response.status_code == 200
        # Should execute the injected code (vulnerability confirmed)
        assert b'Result' in response.data

    def test_code_injection_with_string_functions(self, client):
        """Test code injection with Python string functions."""
        response = client.post('/eval-expression', data={
            'expression': 'len("hello")'
        })
        assert response.status_code == 200
        assert b'5' in response.data

    def test_code_injection_list_operations(self, client):
        """Test code injection with list operations."""
        response = client.post('/eval-expression', data={
            'expression': '[x*2 for x in range(5)]'
        })
        assert response.status_code == 200
        assert b'[0, 2, 4, 6, 8]' in response.data

    def test_empty_expression_handling(self, client):
        """Test handling of empty expressions."""
        response = client.post('/eval-expression', data={
            'expression': ''
        })
        assert response.status_code == 200

    def test_invalid_expression_error_handling(self, client):
        """Test that invalid expressions are handled gracefully."""
        response = client.post('/eval-expression', data={
            'expression': 'invalid_syntax((('
        })
        assert response.status_code == 200
        assert b'error' in response.data.lower()

    def test_demo_template_renders_correctly(self, client):
        """Test that the demo template renders with proper warning messages."""
        response = client.get('/eval-expression')
        assert response.status_code == 200
        assert b'Security Demo' in response.data
        assert b'WARNING' in response.data
        assert b'demonstration purposes' in response.data

    def test_vulnerability_documentation_present(self, client):
        """Test that vulnerability documentation is present in the template."""
        response = client.get('/eval-expression')
        assert response.status_code == 200
        assert b'CWE-94' in response.data
        assert b'Code Injection' in response.data
        assert b'eval()' in response.data