"""
Flask-Frozen Static Site Generator for DevSecOps Demo Application

This script uses Flask-Frozen to convert dynamic Flask routes into static HTML files
for deployment to GitLab Pages.

Security Note: Vulnerable demonstration routes are excluded from static generation
to prevent security issues in the deployed static site.
"""
from flask_frozen import Freezer
from app import app

# Configure Flask-Frozen for static site generation
# Exclude vulnerable routes and POST-only endpoints from static generation
app.config['FREEZER_IGNORE_ENDPOINTS'] = [
    'admin_login',          # Command injection vulnerability (CWE-78)
    'check_username',       # SQL injection vulnerability (CWE-89)
    'get_file',             # Path traversal vulnerability (CWE-22)
    'submit_contact_form',  # POST-only route
    'batch_transform',      # POST-only batch processing route
]

# Use root-relative URLs for GitLab Pages deployment
# GitLab Pages path_prefix handles routing at the web server level
app.config['FREEZER_RELATIVE_URLS'] = False

freezer = Freezer(app)

if __name__ == '__main__':
    try:
        freezer.freeze()
        print("Static site generation completed successfully!")
    except Exception as e:
        # Allow freezing to continue even if some URLs fail
        # This mimics the `|| true` behavior in CI
        print(f"Warning: Freezing completed with errors (expected): {e}")
        print("Check build/ directory for generated files.")

# Notes on Flask-Frozen deployment:
# 1. Routes without templates return simple HTML to avoid crashes
# 2. Vulnerable routes are excluded via FREEZER_IGNORE_ENDPOINTS
# 3. Generated files go to build/ directory (moved to public/ in CI)
# 4. Some routes may fail with 400/500 errors - handled by try/except
# 5. CSS/JS/images in static/ are automatically included
