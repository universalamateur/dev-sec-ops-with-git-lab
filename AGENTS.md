# DevSecOps Demo App - Agent Instructions

## Design Principle: KISS

**Keep It Simple, Stupid** - This is a demo application for GitLab DevSecOps workshops. Prioritize clarity over sophistication.

- Prefer straightforward solutions over clever ones
- No premature optimization or speculative features
- Three instances of duplication > one complex abstraction
- Clear, readable code > compact, clever code

## Project Context

Flask security demonstration app for GitLab workshops showcasing CI/CD pipelines, security scanning (SAST, DAST, Container, Dependency, Secret Detection), and GitLab Duo AI capabilities. Contains **intentional security vulnerabilities** for educational purposes.

## Tech Stack

- **Backend**: Flask 3.x, Python 3.11+
- **Database**: SQLite3 (`users.db`)
- **Frontend**: Jinja2 templates, Bootstrap
- **Testing**: pytest (97% coverage, 33 tests)
- **CI/CD**: GitLab CI/CD, Buildah containers
- **Static Site**: Flask-Frozen for GitLab Pages

## Project Structure

```
app.py              # Flask routes, security demos
templates/          # Jinja2 templates
static/             # CSS, JS, images
test/               # pytest tests
freezer.py          # Static site generator
SubComponentA/B/C/  # Microservice pipeline demos
runBooks/           # Demo documentation
```

## Code Conventions

### Python

- Python 3.11+, PEP 8 style
- Use `python3`/`pip3` (not `python`/`pip`)
- f-strings for formatting
- Type hints encouraged

### Flask Patterns

- Routes return `render_template()` or `redirect()`
- Use `flash()` for user messages

### Testing

- Run: `source .venv/bin/activate && python -m pytest --cov --cov-report term`
- Maintain 97%+ coverage

### Commits

Format: `<type>(<scope>): <description>`

- `feat:` new feature | `fix:` bug fix | `docs:` documentation | `chore:` maintenance

## Critical Rules

### DO NOT FIX - Intentional Demo Vulnerabilities

These exist for security scanning demonstrations:

#### Application Vulnerabilities (SAST Detection)

| CWE | Vulnerability | Location |
|-----|--------------|----------|
| CWE-78 | Command Injection | `app.py` `/admin-login` |
| CWE-89 | SQL Injection | `app.py` `/check-username` |
| CWE-22 | Path Traversal | `app.py` `/get-file/<filename>` |
| CWE-79 | XSS | `/submit-contact-form` |
| CWE-798 | Hardcoded Credentials | `app.py:17-19` (AWS credentials) |

#### Dependency Vulnerabilities (Dependency Scanning)

| Package | CVE | Severity |
|---------|-----|----------|
| urllib3==1.26.11 | CVE-2023-43804, CVE-2025-66418 | Medium/High |
| Pillow==10.0.0 | CVE-2023-50447 | Critical |
| PyYAML==5.3.1 | CVE-2020-14343 | Critical |

#### Container Vulnerabilities (Container Scanning)

- Dockerfile running as root user
- Debug mode enabled

#### Code Quality Violations (Flake8 Detection)

| Code | Violation | Location |
|------|-----------|----------|
| E711 | Comparison to None using `==` | `app.py:482` |
| E712 | Comparison to True/False | `app.py:488-490` |
| F841 | Unused local variables | `app.py:496-497` |
| E101 | Mixed spaces and tabs | `app.py:472-473` |
| E265 | Block comment missing space | `app.py:515` |
| E225/E231 | Missing whitespace | `app.py:519,523` |
| E302 | Missing blank lines | `app.py:510` |
| C901 | High cyclomatic complexity | `app.py:527` |

**NEVER modify or "fix" these without explicit approval.**

### Require Approval

- Installing new Python packages
- Modifying CI/CD files (`.gitlab-ci.yml`)
- Pushing to protected branches
- Changes to vulnerable routes
- Database schema changes
- Updating vulnerable dependencies in `requirements.txt`

### Security Scanners

Security scanners are configured via **GitLab CI Templates** in `.gitlab-ci.yml`:

- **Templates**: SAST, Container Scanning, Dependency Scanning, Secret Detection
- **Code Quality**: Flake8 (component), SonarCloud (custom job)
- **Stage**: All run in `❄️ Security` stage
- **Static Reachability**: Enabled for dependency scanning (Python, JS, Java)

## Common Tasks

### Adding a Route

1. Define in `app.py`
2. Create template in `templates/`
3. Add to `freezer.py` if static generation needed
4. Add test in `test/`

### Running Locally

```bash
source .venv/bin/activate
pip install -r requirements.txt
python -m flask run
```

### Generating Static Site

```bash
source .venv/bin/activate
python3 freezer.py
# Output: build/ directory
```

## GitLab Integration

- **Project ID**: `77056053`
- **Path**: `gl-demo-ultimate-fsieverding/Duo-Foundry/dev-sec-ops-with-git-lab-in-duo-foundry`
- **Pages URL**: <https://gl-demo-ultimate-fsieverding.gitlab.io/Duo-Foundry/dev-sec-ops-with-git-lab-in-duo-foundry/>
- Use GitLab MCP tools for issues/MRs, `glab` CLI for quick queries

## Jira Integration

This project uses **Jira for planning** via MCP integration.

- **Jira Instance**: `gitlab-mcp.atlassian.net`
- **Project Name**: `devsecops-app`
- **Project Key**: `SCRUM`
- **Cloud ID**: `c4efa90a-aeed-4f51-bfe2-d9f11336d8c7`
- **MCP Tools**: Use `mcp__Jira__*` tools for all Jira operations

### Key Jira MCP Tools

| Tool | Purpose |
|------|---------|
| `mcp__Jira__search` | Search for issues |
| `mcp__Jira__getJiraIssue` | Get issue details (e.g., SCRUM-9) |
| `mcp__Jira__createJiraIssue` | Create new issues |
| `mcp__Jira__editJiraIssue` | Update issues |
| `mcp__Jira__searchJiraIssuesUsingJql` | Advanced JQL queries |

### Current Open Issues (44 total)

#### Security Vulnerabilities (Intentional - Demo)

| Key | Summary | Type |
|-----|---------|------|
| SCRUM-35 | OS Command Injection in admin_login (CWE-78) | Bug |
| SCRUM-36 | SQL Injection in check_username (CWE-89) | Bug |
| SCRUM-38 | Path Traversal in get_file route (CWE-22) | Bug |
| SCRUM-37 | Reflected XSS in submit_contact_form | Bug |
| SCRUM-39 | Hardcoded Flask Secret Key | Bug |
| SCRUM-40 | Reflected XSS in check_username route | Bug |

#### Code Quality Issues

| Key | Summary | Type |
|-----|---------|------|
| SCRUM-41 | High Cognitive Complexity in admin_login | Task |
| SCRUM-42 | High Cognitive Complexity in security_scanner.py | Task |
| SCRUM-43 | Duplicate String Literal in app.py | Task |
| SCRUM-44 | Bare except clause in fuzz.py | Task |
| SCRUM-4 | Fix Flake8 Code Quality Violations | Bug |

#### Feature Requests

| Key | Summary | Type |
|-----|---------|------|
| SCRUM-2 | Enhance DevSecOps Demo with Advanced Security Testing | Story |
| SCRUM-5 | Add Additional Educational Security Vulnerabilities | Story |
| SCRUM-10 | Implement Multi-Factor Authentication (MFA) | Story |
| SCRUM-15 | Batch Transform Feature Implementation | Story |

#### Infrastructure & Pipeline

| Key | Summary | Type |
|-----|---------|------|
| SCRUM-11 | Fix Container Scanning Pipeline Error | Bug |
| SCRUM-14 | MCP Server Integration Testing | Task |

### Usage Guidelines

1. Use Jira MCP for planning and tracking tasks
2. Reference Jira issues in commits/MRs (e.g., `SCRUM-9`)
3. Link GitLab MRs to Jira issues for traceability
4. Use Cloud ID `c4efa90a-aeed-4f51-bfe2-d9f11336d8c7` for all Jira API calls
