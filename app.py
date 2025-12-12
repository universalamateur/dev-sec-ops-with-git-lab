#!/usr/bin/env python3
"""
DevSecOps Demo Application

Flask-based web application demonstrating security vulnerabilities for educational purposes.
Includes intentional vulnerabilities for GitLab security scanning demonstrations.
"""

# =============================================================================
# ⚠️ INTENTIONAL VULNERABILITY - CWE-798: Hardcoded Credentials
# =============================================================================
# These are demo-safe FAKE AWS credentials for GitLab Secret Detection demo.
# AWS example credentials are publicly documented and will NOT work with AWS.
# DO NOT replace with real credentials - this is for security scanning demos only.
# Detection: GitLab Secret Detection scanner will flag these as hardcoded secrets.
# =============================================================================
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
AWS_REGION = "us-west-2"

import datetime
import os
import sqlite3
import subprocess
from hashlib import sha256
from typing import Optional, Tuple
from urllib.parse import unquote

import sentry_sdk
from flask import Flask, request, render_template, redirect, url_for, flash, send_file, session
import pytz

# =============================================================================
# Vulnerable Dependencies (Intentional for Dependency Scanning demo)
# =============================================================================
# These packages are listed in requirements.txt with known CVEs.
# GitLab Dependency Scanning will detect these vulnerabilities.
# The vulnerable code paths are NOT executed in this application.
# Imports are optional - app works without them installed locally.
# =============================================================================
try:
    import urllib3  # CVE-2023-43804 - Cookie header leak, CVE-2025-66418 - DoS
except ImportError:
    urllib3 = None

try:
    import PIL  # CVE-2023-50447 - Arbitrary Code Execution (Critical)
except ImportError:
    PIL = None

try:
    import yaml  # CVE-2020-14343 - Arbitrary code execution (Critical)
except ImportError:
    yaml = None

# Initialize Sentry for error monitoring and APM
# DSN is loaded from environment variable for security, with fallback for development
sentry_sdk.init(
    dsn=os.environ.get(
        "SENTRY_DSN",
        "https://c737ffe527197ef9a3b75850cf0f6df4@o4510494722818048.ingest.de.sentry.io/4510494731927632"
    ),
    # Enable performance monitoring
    traces_sample_rate=1.0,
    # Enable profiling for performance insights
    profiles_sample_rate=1.0,
    # Set environment from ENV variable or default to development
    environment=os.environ.get("SENTRY_ENVIRONMENT", "development"),
    # Send default PII (be careful in production with real user data)
    send_default_pii=True,
    # Enable Flask integration features
    integrations=[],
    # Release version tracking
    release=os.environ.get("CI_COMMIT_TAG", os.environ.get("CI_COMMIT_SHORT_SHA", "local")),
)

app = Flask(__name__)

TRANSFORMATION_TYPES = {
    'nato': 'NATO Phonetic Alphabet',
    'uppercase': 'Uppercase with Underscore',
    'hash': 'SHA-256 Hash'
}

# NATO Alphabet dictionary
NATO_ALPHABET = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliet',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'
}

# Secret key for session management
app.secret_key = 'your_secret_key'


# Database initialization
def init_db():
    """Initialize the SQLite database with users table."""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY, username TEXT)''')
    conn.commit()
    conn.close()


init_db()


@app.route('/')
def home():
    """Render the home page."""
    return render_template('home.html', title='Home Page')


@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    """
    Handle admin login functionality with optional vulnerability demonstration.

    This route demonstrates both secure and vulnerable authentication methods:
    - Default: Secure file reading method
    - With ?vulnerable=true: Command injection vulnerability for demo

    SECURITY VULNERABILITY: When vulnerable=true parameter is used,
    this function intentionally uses subprocess with shell=True to demonstrate
    command injection vulnerability for GitLab security scanning demo.

    Returns:
        For GET: Rendered admin login template
        For POST: Redirect to either admin dashboard or back to login page
    """
    if request.method == 'POST':
        submitted_username = request.form['username']
        submitted_password = request.form['password']
        use_vulnerable_method = request.args.get('vulnerable') == 'true'

        try:
            authenticated = False

            if use_vulnerable_method:
                # VULNERABILITY: Command Injection for demo purposes
                command = f"grep '{submitted_username}:{submitted_password}' /app/users.txt"
                try:
                    result = subprocess.check_output(command, shell=True).decode('utf-8')
                    authenticated = bool(result.strip())
                except subprocess.CalledProcessError:
                    authenticated = False
            else:
                # Secure method - read file directly
                users_file_path = '/app/users.txt'
                if os.path.exists(users_file_path):
                    with open(users_file_path, 'r', encoding='utf-8') as file:
                        for line in file:
                            if line.strip() == f"{submitted_username}:{submitted_password}":
                                authenticated = True
                                break
                else:
                    flash('Authentication system error: users file not found.', 'danger')
                    return redirect(url_for('admin_login'))

            if authenticated:
                flash('Login successful.', 'success')
                return redirect(url_for('admin_dashboard'))

            flash('Invalid username or password.', 'danger')

        except (FileNotFoundError, IOError, OSError):
            flash('Authentication system error.', 'danger')

        return redirect(url_for('admin_login'))

    return render_template('admin_login.html')


# Create a route which multiplies two integers and gives back the result

@app.route('/multiply/<int:num1>/<int:num2>')
def multiply_numbers(num1, num2):
    """
    Multiply two integers and return the result.

    This route takes two integers as input parameters and returns their product.

    Args:
        num1: The first integer
        num2: The second integer

    Returns:
        A string containing the product of the two integers
    """
    result = num1 * num2
    return f"The product of {num1} and {num2} is {result}"


# Vulnerable route with SQL injection
@app.route('/check-username', methods=['GET', 'POST'])
def check_username():
    """
    Handle username checking functionality.

    This route:
    1. Displays a form to input a username on GET requests
    2. Checks if the username exists in the database on POST requests

    SECURITY VULNERABILITY: This function intentionally contains an SQL injection
    vulnerability in how it builds the database query.

    On POST:
    - Takes username from form submission
    - Creates a SQL query by direct string interpolation (vulnerable to SQL injection)
    - Connects to the database and executes the query
    - Returns a message indicating whether the username was found

    Returns:
        For GET: Rendered template with username check form
        For POST: String response with search result

    Note for testing:
    - This function is tested using mock patching for sqlite3.connect
      to avoid actual database access in tests
    - The template rendering is also mocked in tests
    """
    if request.method == 'POST':
        username = request.form['username']

        # VULNERABILITY: SQL Injection
        # This query is vulnerable to SQL injection attacks
        query = f"SELECT * FROM users WHERE username = '{username}'"

        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute(query)
        result = c.fetchone()
        conn.close()

        if result:
            return f"Username '{username}' is present in the database"

        return f"Username '{username}' is not present in the database"
    # Return simple HTML instead of template (for Flask-Frozen compatibility)
    return '''
    <!DOCTYPE html>
    <html><head><title>Check Username - Demo</title></head>
    <body><h1>Check Username (SQL Injection Demo)</h1>
    <p><strong>Note:</strong> This route contains intentional SQL injection vulnerability (CWE-89) for educational purposes.</p>
    <p>This demo route is not included in the static GitLab Pages deployment for security reasons.</p>
    </body></html>
    '''


@app.route('/admin-dashboard')
def admin_dashboard():
    """Display the admin dashboard page."""
    # Placeholder for the admin dashboard page
    return 'Welcome to the Admin Dashboard!'


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html', title='About Us')


@app.route('/submit-contact-form', methods=['POST'])
def submit_contact_form():
    """Process contact form submission (XSS vulnerability demo)."""
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    # Process the form data (e.g., save it to a database or send an email)
    # For now, just print it to the console
    print(f"Name: {name}, Email: {email}, Message: {message}")
    # Reflecting back user input without sanitization
    return f"Thank you {name}, we will contact you at {email}. Your message was: {message}"


@app.route('/hello-world')
def hello_world():
    """Display hello world message with London time."""
    london_tz = pytz.timezone('Europe/London')
    current_time = datetime.datetime.now(london_tz)
    return f"Hello World! The current time in London is {current_time}"


@app.route('/echo-alphabet/<string:input_string>')
def echo_alphabet(input_string):
    """
    This route takes a string as input and returns the string with each character
    replaced by its corresponding letter in the alphabet.
    For example, if the input is "hello", the output will be "EHKMP".
    """
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    output = ''.join(alphabet[alphabet.index(char.upper())] for char in input_string)
    return output

# VULNERABILITY: Path Traversal
# This route is vulnerable to path traversal attacks


@app.route('/get-file/<path:filename>')
def get_file(filename):
    """
    Serve a file from the server's file system.

    This route takes a filename as input parameter and returns the file's content
    by joining it with a base directory.

    SECURITY VULNERABILITY: This function intentionally contains a path traversal
    vulnerability by not properly validating or sanitizing the filename parameter.

    Args:
        filename: The path to the file, relative to the base directory

    Returns:
        The file content using Flask's send_file function

    Note for testing:
    - This function is tested using mock patching for os.path.join and send_file
      to avoid actual file system access in tests
    - The function should be a target for security testing to detect path traversal
    """
    # Vulnerability: No validation or sanitation of user input
    # Attackers can use relative paths like '../../../etc/passwd' to access
    # files outside the intended directory
    file_path = os.path.join('/app/files', filename)
    return send_file(file_path)


def convert_to_nato(input_string: str) -> str:
    """
    Convert input string to NATO phonetic alphabet.

    Args:
        input_string: The string to convert

    Returns:
        String converted to NATO phonetic alphabet

    Note: Includes content filtering for certain inputs
    """
    if not input_string:
        return "Error: Input string is empty"

    # Content filtering for demo purposes
    filtered_inputs = ["HH", "AH", "ACAB", "WP"]
    if input_string.upper() in filtered_inputs:
        return "No output will be generated for this input."

    result = []
    for char in input_string.upper():
        if char.isalpha():
            result.append(NATO_ALPHABET.get(char, char))
        else:
            result.append(char)
    return ' '.join(result)


def validate_input(input_string: str) -> Tuple[bool, Optional[str]]:
    """
    Validate the input string for transformation.

    Args:
        input_string: The string to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not input_string or input_string.isspace():
        return False, "Input string cannot be empty"

    if len(input_string.strip()) > 1000:
        return False, "Input string too long (max 1000 characters)"

    return True, None


@app.route('/transform', methods=['GET', 'POST'])
@app.route('/nato-echo', defaults={'input_string': ''}, methods=['GET'])
@app.route('/nato-echo/', defaults={'input_string': ''}, methods=['GET'])
@app.route('/nato-echo/<path:input_string>', methods=['GET'])
def transform_string(input_string=None):
    """
    Unified transformation route handling both form-based and URL-based input.
    Supports NATO, uppercase, and hash transformations.

    For /nato-echo routes: Direct NATO conversion from URL parameter
    For /transform route: Form-based transformation with multiple types
    """
    # Handle NATO echo routes (URL-based input)
    if input_string is not None:
        decoded_input = unquote(input_string) if input_string else ''
        if not decoded_input:
            # Return simple HTML for empty input (for Flask-Frozen compatibility)
            return '''<!DOCTYPE html>
            <html><head><title>NATO Phonetic Converter</title></head>
            <body><h1>NATO Phonetic Alphabet Converter</h1>
            <p>Enter text in the URL: /nato-echo/YOUR_TEXT</p>
            <p>Example: <a href="/nato-echo/HELLO">/nato-echo/HELLO</a></p>
            </body></html>''', 200
        result = convert_to_nato(decoded_input)
        return result

    # Handle transform route (form-based input)
    if request.method == 'POST':
        input_string = request.form.get('input_string', '')
        transform_type = request.form.get('transform_type', '')

        # Validate input
        is_valid, error_message = validate_input(input_string)
        if not is_valid:
            return render_template('transform.html', title='String Transformer',
                                   error=error_message, transformation_types=TRANSFORMATION_TYPES)

        # Perform transformation
        if transform_type == 'nato':
            result = convert_to_nato(input_string)
        elif transform_type == 'uppercase':
            result = input_string.upper().replace(' ', '_')
        elif transform_type == 'hash':
            result = sha256(input_string.encode()).hexdigest()
        else:
            error_message = "Invalid transformation type selected"
            return render_template('transform.html', title='String Transformer',
                                   error=error_message, transformation_types=TRANSFORMATION_TYPES)

        # Simple session-based caching
        if 'transformations' not in session:
            session['transformations'] = {}
        session['transformations'][f"{input_string}_{transform_type}"] = result
        session.modified = True

        return render_template('transform.html', title='String Transformer',
                               result=result, transformation_types=TRANSFORMATION_TYPES)

    return render_template('transform.html', title='String Transformer',
                           transformation_types=TRANSFORMATION_TYPES)


@app.route('/contact')
def contact():
    """Render the contact page."""
    return render_template('contact.html', title='Contact Us')


@app.route('/cached-transformations')
def cached_transformations():
    """
    Display cached transformations from session storage.
    """
    transformations = session.get('transformations', {})
    return f"Cached transformations: {transformations}"


# =============================================================================
# User Registration and Profile Management (KAN-9)
# =============================================================================

def validate_registration(username, email, password, confirm_password):
    """Validate user registration input."""
    errors = []
    if len(username) < 3 or len(username) > 30:
        errors.append("Username must be between 3 and 30 characters")
    if '@' not in email or '.' not in email:
        errors.append("Invalid email format")
    if len(password) < 8:
        errors.append("Password must be at least 8 characters")
    if password != confirm_password:
        errors.append("Passwords do not match")
    return errors


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration."""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        # Validate input
        errors = validate_registration(username, email, password, confirm_password)
        if errors:
            for error in errors:
                flash(error, 'error')
            return redirect(url_for('register'))

        # Check if username already exists
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute("SELECT id FROM users WHERE username = ?", (username,))
        if c.fetchone():
            flash('Username already exists', 'error')
            conn.close()
            return redirect(url_for('register'))

        # INTENTIONAL BUG: Using undefined 'password_hasher' instead of 'sha256'
        # This will cause a NameError when the route is accessed
        hashed_password = password_hasher(password.encode()).hexdigest()

        # Insert new user
        c.execute(
            "INSERT INTO users (username, email, password_hash, display_name, created_at, is_active) VALUES (?, ?, ?, ?, ?, ?)",
            (username, email, hashed_password, username, datetime.datetime.now(), True)
        )
        conn.commit()
        conn.close()

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('admin_login'))

    return render_template('register.html')


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    """Handle user profile view and updates."""
    # Check if user is logged in (simplified - would use session in real app)
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login to view your profile', 'error')
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        display_name = request.form.get('display_name', '').strip()

        c.execute(
            "UPDATE users SET email = ?, display_name = ? WHERE id = ?",
            (email, display_name, user_id)
        )
        conn.commit()
        flash('Profile updated successfully', 'success')

    c.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = c.fetchone()
    conn.close()

    return render_template('profile.html', user=user)


@app.route('/profile/change-password', methods=['POST'])
def change_password():
    """Handle password change."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login first', 'error')
        return redirect(url_for('admin_login'))

    current_password = request.form.get('current_password', '')
    new_password = request.form.get('new_password', '')
    confirm_new_password = request.form.get('confirm_new_password', '')

    if new_password != confirm_new_password:
        flash('New passwords do not match', 'error')
        return redirect(url_for('profile'))

    if len(new_password) < 8:
        flash('New password must be at least 8 characters', 'error')
        return redirect(url_for('profile'))

    conn = sqlite3.connect('users.db')
    c = conn.cursor()

    # Verify current password
    current_hash = sha256(current_password.encode()).hexdigest()
    c.execute("SELECT id FROM users WHERE id = ? AND password_hash = ?", (user_id, current_hash))
    if not c.fetchone():
        flash('Current password is incorrect', 'error')
        conn.close()
        return redirect(url_for('profile'))

    # Update password
    new_hash = sha256(new_password.encode()).hexdigest()
    c.execute("UPDATE users SET password_hash = ? WHERE id = ?", (new_hash, user_id))
    conn.commit()
    conn.close()

    flash('Password changed successfully', 'success')
    return redirect(url_for('profile'))


@app.route('/profile/delete', methods=['POST'])
def delete_account():
    """Handle account deletion (soft delete)."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login first', 'error')
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("UPDATE users SET is_active = FALSE WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()

    session.clear()
    flash('Your account has been deleted', 'success')
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)


# =============================================================================
# ⚠️ INTENTIONAL CODE QUALITY VIOLATIONS - For GitLab Code Quality Demo
# =============================================================================
# These code patterns are intentionally included to demonstrate flake8 detection.
# DO NOT use these patterns in production code!
# Detection: GitLab Code Quality scanner (flake8) will flag these issues.
# =============================================================================

# E101: indentation contains mixed spaces and tabs
def mixed_indentation_example():
	 x = 1  # This line has a tab then space - E101
	 return x

# W291: trailing whitespace
def trailing_whitespace_demo():
    """This function has trailing whitespace on line above."""
    return "demo"

# E711: comparison to None should be 'if x is None:'
def none_comparison_violation(value):
    if value == None:  # E711 - should use 'is None'
        return "empty"
    return value

# E712: comparison to True/False should be 'if x:' or 'if not x:'
def bool_comparison_violation(flag):
    if flag == True:  # E712 - should use 'if flag:'
        return "enabled"
    if flag == False:  # E712 - should use 'if not flag:'
        return "disabled"
    return "unknown"

# F841: local variable assigned but never used
def unused_variable_demo():
    unused_var = "I'm never used"  # F841
    another_unused = 42  # F841
    return "done"

# W503/W504: line break before/after binary operator (configurable)
def line_break_operator_demo(a, b, c):
    result = (a
        + b  # Line break after operator - varies by config
        + c)
    return result

# E302: expected 2 blank lines, found 1
def insufficient_blank_lines():
    pass
def another_function_too_close():  # E302 - needs 2 blank lines before
    pass


# E265: block comment should start with '# '
#No space after hash - E265

# E225: missing whitespace around operator
def missing_whitespace():
    x=1+2  # E225 - should be x = 1 + 2
    return x

# E231: missing whitespace after ','
def missing_comma_space(a,b,c):  # E231
    return a+b+c

# C901: function is too complex (cyclomatic complexity)
def overly_complex_function(x):
    """Intentionally complex function for demo."""
    if x == 1:
        return "one"
    elif x == 2:
        return "two"
    elif x == 3:
        return "three"
    elif x == 4:
        return "four"
    elif x == 5:
        return "five"
    elif x == 6:
        return "six"
    elif x == 7:
        return "seven"
    elif x == 8:
        return "eight"
    elif x == 9:
        return "nine"
    elif x == 10:
        return "ten"
    elif x == 11:
        return "eleven"
    elif x == 12:
        return "twelve"
    else:
        return "other"
