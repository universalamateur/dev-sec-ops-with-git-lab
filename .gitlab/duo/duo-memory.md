# GitLab Duo Memory File

## Project Overview

**DevSecOps Demo Application** - Flask-based security demonstration app for GitLab workshops.

### Key Information

- **Project ID**: `60714849`
- **Path**: `gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app`
- **Group ID**: `91682495`
- **Default Branch**: `main`
- **Pages URL**: https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/

### Current State (December 2025)

- **Test Coverage**: 97% (33 tests)
- **Pipeline Status**: All stages passing
- **Security Scanners**: 6 active
  - CI YAML: Flake8 (code quality), SonarCloud (static analysis)
  - Scan Policies: SAST, Container Scanning, Dependency Scanning, Secret Detection
- **Advanced SAST**: Enabled with cross-file taint tracking

### Intentional Vulnerabilities (DO NOT FIX)

#### Application (SAST Detection)
| CWE | Vulnerability | Location |
|-----|--------------|----------|
| CWE-78 | Command Injection | `app.py` `/admin-login` |
| CWE-89 | SQL Injection | `app.py` `/check-username` |
| CWE-22 | Path Traversal | `app.py` `/get-file/<filename>` |
| CWE-79 | XSS | `/submit-contact-form` |
| CWE-798 | Hardcoded Credentials | `app.py:17-19` |

#### Dependencies (Dependency Scanning)
| Package | CVE | Severity |
|---------|-----|----------|
| urllib3==1.26.11 | CVE-2023-43804, CVE-2025-66418 | Medium/High |
| Pillow==10.0.0 | CVE-2023-50447 | Critical |
| PyYAML==5.3.1 | CVE-2020-14343 | Critical |

#### Code Quality (Flake8 Detection)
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

#### Container (Container Scanning)
- Dockerfile running as root user
- Debug mode enabled
- Docker client installed (container escape demo)

### Pipeline Configuration

- **Strategy**: Protected-First (MR events, git tags, protected branches only)
- **Stages**: `.pre`, `build`, `Security`, `test`, `Run`, `deploy`, `Stop`, `cleanup`
- **Optimizations**: Pip caching, GIT_STRATEGY:none for deploys, interruptible jobs

### MCP Server Configuration

Available MCP servers in `.gitlab/duo/mcp.json`:
- **Jira**: Atlassian integration for issue tracking
- **Sentry**: Error monitoring integration
- **Memory**: Knowledge graph for session persistence
- **Context7**: Library documentation lookup
- **SonarQube**: Code quality metrics (requires Docker)

### Demo Resources

- **Runbooks**: `/runBooks/Plan_Demo.md` - 20-minute walkthrough
- **Features Guide**: `/runBooks/GitLab-Features-Showcase-Recommendations.md`
- **Container Security**: `/runBooks/ContainerSecurityVulnerabilities.md`

### Quick Commands

```bash
# Setup
source .venv/bin/activate && pip install -r requirements.txt

# Run tests
python -m pytest --cov --cov-report term

# Start server
flask run

# Generate static site
python3 freezer.py
```
