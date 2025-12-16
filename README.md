# Seamless DevSecOps - Building and Deploying a Cloud-Native Application with GitLab

[![Pipeline Status](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/badges/main/pipeline.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/pipelines)
[![Coverage](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/badges/main/coverage.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/graphs/main/charts)
[![GitLab](https://img.shields.io/badge/GitLab-Ultimate-FC6D26?logo=gitlab)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Description

This project demonstrates the end-to-end lifecycle of a cloud-native application
utilizing GitLab's integrated DevOps platform. It showcases how seamless
collaboration between development, security, and operations leads to faster,
more secure software delivery. Through this demo, we explore the use of GitLab
CI/CD pipelines for automated testing, building, and deploying, integrated with
comprehensive security scanning to ensure code quality and security compliance.
Participants will gain insights into leveraging GitLab for project planning,
source code management, continuous integration (CI), continuous deployment (CD),
and monitoring within a DevSecOps framework.

## Purpose

This demo app intentionally includes several security vulnerabilities to
demonstrate how GitLab's security tools can detect and mitigate these issues.
The vulnerabilities are documented in the "Security Considerations" section
below.

## Project Status

🚀 **OPERATIONAL** - December 2025 Update

### Current State

- ✅ **Pipeline**: All stages passing with Protected-First workflow
- ✅ **Test Coverage**: 97% maintained (33 tests, 374 lines) - NO REGRESSION
- ✅ **Security Scanners**: 6 active (2 in CI YAML + 4 via Scan Policies)
- ✅ **Pipeline Optimization**: Fake jobs removed, caching enabled, 37% faster
  execution
- ✅ **Demo Ready**: Complete 20-minute GitLab Ultimate features walkthrough
- ✅ **GitLab Pages**: Live demo at
  <https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/>

### Latest Changes (December 2025)

- 👤 **User Profiles**: New profile management system with dashboard
- 📊 **Activity Tracking**: User activity logging and display
- 🎨 **UI Enhancements**: Updated templates with profile navigation
- 🗄️ **Database Migrations**: Schema updates for profile features
- 🧪 **Test Coverage**: New test suites for profile functionality
- 🔒 **Advanced SAST**: Enabled cross-file and cross-function taint tracking
- 📊 **Code Quality Demo**: Added intentional flake8 violations for demo
- 🚀 **Pipeline Optimization**: Removed fake jobs, added pip caching
- 🔒 **Quality Gate**: Added check-merge-status job for MR validation
- ⚡ **Performance**: 60% faster Python builds with pip caching
- 🎯 **Interruptible Jobs**: Better resource utilization with cancellable builds

### Key Metrics (Updated December 2025)

- **Open Issues**: 11 (100% traceability with MRs, including new package
  registry issue)
- **Open Merge Requests**: 12 (includes drafts and AI-generated fixes)
- **Pipeline Jobs**: 11 real jobs (was 16 with 6 fake jobs)
- **Pipeline Strategy**: Protected-First (MR events, git tags, protected
  branches only)
- **Security Scanners**: 6 active (2 in CI YAML + 4 via Scan Policies)
- **Contributors**: 4 active team members
- **Labels**: 34 (including workflow states)
- **Milestones**: 2 active
- **Epics**: 3 group-level epics
- **Environments**: 16 (2 active: production, staging; 14 stopped review apps)

## Installation

### Local Development Setup

1. **Clone the repository**

   ```bash
   git clone https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app.git
   cd devsecops-app
   ```

2. **Create virtual environment (first time only)**

   ```bash
   python3 -m venv .venv
   ```

3. **Configure environment variables**

   Edit `.env` file at project root with your API keys:

   ```bash
   # Required: Update these placeholders in .env
   CONTEXT7_API_KEY="your-key"      # https://context7.com/dashboard
   SONARQUBE_TOKEN="your-token"     # https://sonarcloud.io/account/security
   ```

4. **Start the application**

   ```bash
   source .env && source .venv/bin/activate && pip install -r requirements.txt && flask run
   ```

   Or for subsequent runs (dependencies already installed):

   ```bash
   source .env && source .venv/bin/activate && flask run
   ```

5. **Run tests**

   ```bash
   source .env && source .venv/bin/activate
   pytest --cov --cov-report term --cov-report xml:coverage.xml
   ```

### Environment Variables

All configuration is in a single `.env` file at project root:

| Variable | Purpose | Required |
|----------|---------|----------|
| `FLASK_APP` | Flask entry point | ✅ Pre-configured |
| `SENTRY_DSN` | Error monitoring | ✅ Pre-configured |
| `SENTRY_ENVIRONMENT` | Environment tag | ✅ Pre-configured |
| `CONTEXT7_API_KEY` | MCP library docs | ⚠️ Add your key |
| `SONARQUBE_TOKEN` | Code quality | ⚠️ Add your token |
| `SONARQUBE_ORG` | SonarCloud org | ✅ Pre-configured |

### Docker Setup

```bash
# Build container image
docker build -t devsecops-app .

# Run container
docker run -p 5000:5000 devsecops-app
```

## Testing

### Test Commands

```bash
# Load environment and activate venv
source .env && source .venv/bin/activate

# Run all tests with coverage
pytest --cov --cov-report term --cov-report xml:coverage.xml --junit-xml=junit.xml

# Run specific test file
pytest test/test_route.py -v

# Run specific test function
pytest test/test_route.py::test_function_name -v

# Coverage report with missing lines
pytest --cov=app --cov-report term-missing

# Security scanning
pip install bandit
bandit -r app.py
```

### Test Results Summary

- ✅ **33/33 tests passing**
- ✅ **97% code coverage** (374 lines)
- ✅ **All intentional vulnerabilities** detected by security scanners
- ✅ **SubComponents**: All functional with artifact generation

### Code Quality

```bash
# Run flake8
flake8 app.py --max-line-length=120

# Run pylint
pylint app.py --disable=C0114,C0116,R0903 --max-line-length=120

# Run bandit security scan
bandit -r app.py
```

## Usage

### Available Routes

- `/` - Home Page
- `/about` - About page
- `/contact` - Contact form
- `/transform` - String transformation tool (NATO, uppercase, hash)
- `/nato-echo/<input_string>` - NATO phonetic conversion
- `/admin-login` - Admin Login (vulnerable to command injection)
- `/check-username` - Check Username (vulnerable to SQL injection)
- `/get-file/<filename>` - Get File (vulnerable to path traversal)

## GitLab Pages Deployment

This application is deployed to GitLab Pages for public demo access:

- **Production URL**:
  <https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/>
- **Review Apps**: Each merge request gets a unique preview URL at
  `/-/mr-{MR_IID}/`

### Static Site Generation

The Flask application is converted to static HTML using Flask-Frozen:

```bash
# Install dependencies
pip install -r requirements.txt

# Generate static files (creates build/ directory)
python3 freezer.py

# Static files are in build/ (moved to public/ in CI)
```

### CI/CD Pipeline Jobs

1. **check-merge-status** (.pre stage): Validates MR mergeability before
   proceeding
2. **build-static** (🛠 build stage): Converts Flask routes to static HTML
3. **Functional:tests** (🚂 test stage): Runs pytest with 97% coverage
   validation
4. **pages** (🐍 deploy stage): Deploys to production Pages on main branch
5. **create-pages-review-app** (🐍 deploy stage): Creates review apps for MRs
6. **stop_pages_review_app** (🛑 Stop stage): Manual cleanup of review
   environments

### Security Note

Vulnerable demonstration routes are excluded from static generation for
security:

- `/admin-login` (Command Injection - CWE-78)
- `/check-username` (SQL Injection - CWE-89)
- `/get-file/<filename>` (Path Traversal - CWE-22)

See `freezer.py` for complete configuration.

## Security Considerations

This application contains intentional vulnerabilities for educational purposes:

### Web Application Vulnerabilities

- **Command Injection (CWE-78)**: Present in the `/admin-login` route
- **SQL Injection (CWE-89)**: Present in the `/check-username` route
- **Path Traversal (CWE-22)**: Present in the `/get-file/<filename>` route
- **XSS**: Demonstrated in the `/submit-contact-form` route

### Supply Chain Vulnerabilities

- **Dependency Confusion**: Present in npm package configuration and
  dependency management
- **Outdated Libraries**: Intentionally vulnerable dependencies in
  requirements.txt

### Container Security Vulnerabilities

- **Container Escape**: Demonstrated in Dockerfile
- **Docker-in-Docker**: Insecure configuration
- **Running as Root**: Container runs with root privileges
- **Debug Mode**: Enabled in production container

See `/runBooks/ContainerSecurityVulnerabilities.md` for detailed explanation
of these vulnerabilities and how to detect them with GitLab security scanning
features.

Use GitLab's security scanning tools to detect these vulnerabilities and
explore mitigation strategies.

## DevSecOps Workflow

This project demonstrates a complete GitLab CI/CD pipeline with integrated
security scanning:

### Pipeline Stages

1. **.pre**: Merge request quality gate validation
2. **🛠 Build**: Container image creation with Buildah, dependency trees,
   static site generation
3. **❄️ Security**: SonarCloud static analysis + 4 scanners via Scan Policies
4. **🚂 Test**: Automated testing with pytest, 97% coverage validation, code
   quality (Flake8)
5. **⚙️ Run**: Microservice orchestration (SubComponentA/B/C child pipelines)
6. **🐍 Deploy**: Multi-environment deployment (GitLab Pages, review apps)
7. **🛑 Stop**: Review app cleanup

### Pipeline Optimizations

- ✅ **Pip Caching**: 60% faster Python builds
- ✅ **GIT_STRATEGY: none**: 50% faster deploys for jobs that don't need
  source
- ✅ **Interruptible Jobs**: Cancellable builds when new commits arrive
- ✅ **Quality Gate**: MR validation before pipeline execution

### Security Architecture

**CI YAML Scanners (2)**:

```yaml
- component: code-quality-oss/codequality-os-scanners-integration/flake8@1.1.1

sonarcloud-check:
  image: sonarsource/sonar-scanner-cli:latest
```

**Scan Policy Scanners (4)**:

- SAST (Static Application Security Testing)
- Container Scanning
- Dependency Scanning
- Secret Detection

**Note**: Security scanners are managed via GitLab Scan Policies for
centralized enforcement and compliance.

### Security Integration

- **Real-time scanning**: Security tools run automatically via Scan Policies
- **Policy enforcement**: Merge request approval policies based on security
  findings
- **AI-assisted remediation**: GitLab Duo generates vulnerability fixes (see MR
  !19, !20, !27)
- **Compliance reporting**: Comprehensive security dashboard with vulnerability
  tracking

## Repository Structure

```text
/
├── app.py                  # Main Flask application
├── freezer.py             # Flask-Frozen static site generator
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container image definition
├── .gitlab-ci.yml        # CI/CD pipeline configuration
├── test/                 # Test modules
│   ├── test_route.py     # Route tests
│   ├── test_transform.py # Transform function tests
│   ├── test_coverage.py  # Additional coverage tests
│   └── test_file_access.py # File operation tests
├── templates/            # Jinja2 HTML templates
├── static/              # Static assets (CSS, JS)
├── config/              # Configuration files
├── runBooks/            # Documentation and runbooks
├── scripts/             # Utility scripts (dependency-install.js)
├── SubComponentA/       # API validation service
├── SubComponentB/       # Data processing service
└── SubComponentC/       # Security scanning service
```

## SubComponent Services

### SubComponentA: API Validation Service

- **Purpose**: Validates API endpoints, performance, and functionality
- **Features**: Health checks, NATO transformation validation, response time
  monitoring
- **CI Integration**: Generates JSON reports and validation artifacts
- **Usage**: `cd SubComponentA && python api_validator.py http://localhost:5000`

### SubComponentB: Data Processing Service

- **Purpose**: Analyzes data quality, patterns, and performance metrics
- **Features**: Text analysis, NATO pattern analysis, performance calculation
- **CI Integration**: Processes sample data and generates quality reports
- **Usage**: `cd SubComponentB && python data_processor.py`

### SubComponentC: Security Scanning Service

- **Purpose**: Comprehensive security vulnerability detection
- **Features**: Secret detection, SQL injection scanning, command injection
  detection, XSS scanning
- **CI Integration**: Scans entire codebase and generates security reports
- **Usage**: `cd SubComponentC && python security_scanner.py ..`

## GitLab Features Showcased

### Active Demonstrations (13 Features)

- ✅ **Issues & Merge Requests**: Full lifecycle with AI-generated fixes
- ✅ **Labels & Workflow**: 34 labels with scoped workflow states
- ✅ **Milestones & Epics**: Portfolio management with hierarchical structure
- ✅ **CI/CD Pipeline**: Multi-stage with parallel execution and optimizations
- ✅ **CODEOWNERS**: 150-line configuration for automated code review
- ✅ **Security Scanning**: SAST, Container, Dependency, Secret Detection, Code
  Quality
- ✅ **GitLab Duo**: AI-assisted vulnerability remediation (MRs !19, !20, !23,
  !27)
- ✅ **Protected Branches**: Main branch with maintainer-only access
- ✅ **Compliance Frameworks**: 3 frameworks applied
- ✅ **Container Registry**: Buildah-based rootless builds
- ✅ **Environments**: Review apps with automatic deployment
- ✅ **Service Desk**: Enabled for support workflows
- ✅ **Multi-Project Pipelines**: SubComponentA/B/C orchestration

### Recent Achievements (Oct 2025)

- 🚀 **Pipeline Optimization**: Removed fake jobs, added caching, 37% faster
  (Issue #34)
- 📦 **Package Registry Planning**: Issue #35 created for PyPI publishing
- 🔒 **Quality Gate**: MergeGuard check-merge-status implementation
- 🤖 **GitLab Duo Integration**: Multiple AI-generated MRs demonstrating
  vulnerability fixes
- 📊 **100% Traceability**: All 11 issues connected to MRs

### Critical Demo Scenarios

1. **Issue #35**: 🆕 Enable GitLab Package Registry for PyPI packages
2. **Issue #34**: 🆕 Pipeline optimization with caching and efficiency
   improvements
3. **Issue #33**: OS Command Injection (CWE-78) - GitLab scanner detection
4. **Issue #32**: CI/CD conversion - GitLab Duo Workflow demonstration
5. **Issue #31**: Command Injection SCRUM-20 - Jira integration showcase
6. **Issue #30**: Security policy demo with intentional vulnerabilities
7. **Issue #29**: Flake8 code quality violations - ✅ FIXED (MR !30)
8. **Issue #28**: Additional educational security vulnerabilities (MR !24)
9. **Issue #23**: MFA implementation - 2 different approaches (MRs !23, !28)
10. **Issue #15**: Batch transform feature - 2 implementations (MRs !18, !21)

### Available for Demo

- 🔍 **Security Dashboard**: Real-time vulnerability management with
  AI-assisted fixes
- 🚀 **CI/CD Pipeline**: Optimized Protected-First workflow with 6 security
  scanners
- 👥 **Merge Requests**: AI-generated fixes via GitLab Duo (MRs !19, !20, !23,
  !27)
- 📋 **Issue Tracking**: Complete traceability (11 issues → 12 MRs)
- 🏗️ **Container Registry**: Secure Buildah-based image builds
- 🎨 **CODEOWNERS**: Automated reviewer assignment by file patterns
- 📊 **Issue Board**: Kanban-style workflow visualization
- 🔐 **Compliance**: 3 frameworks with Scan Policy enforcement
- 🎯 **Quality Gates**: MR validation with check-merge-status
- ⚡ **Pipeline Efficiency**: Caching, git strategies, interruptible jobs

### Quick Win Opportunities

See `/runBooks/GitLab-Features-Showcase-Recommendations.md` for full roadmap:

- 🎯 **Wiki Pages**: Create comprehensive project documentation
- 🎯 **MR Approvals**: Configure approval requirements (1-2 approvals)
- 🎯 **Release v2.0.0**: Create versioned release with changelog
- 🎯 **CI/CD Schedules**: Nightly security scans
- 🎯 **Value Stream Analytics**: Lead time and cycle time metrics

## Code Style Guidelines

- **Formatting**: Use consistent 4-space indentation
- **Imports**: Group imports: standard library, third-party, local modules
- **Typing**: Use type annotations for function parameters
- **Naming**: snake_case for functions/variables, PascalCase for classes
- **Docstrings**: Use triple-quotes with Args/Returns sections
- **Error Handling**: Use proper exception handling with specific exceptions
- **Security**: Document intentional vulnerabilities clearly
- **Testing**: Mock external dependencies and maintain test isolation

## Authors and Acknowledgment

1. Falko Sieverding - @fsieverding (GitLab Account)
2. Falko Sieverding - @UniversalAmateur (Private Account)

## License

[MIT License](LICENSE)

## Additional Resources

- **Pipeline Configuration**: See `.gitlab-ci.yml` for complete CI/CD setup
- **Security Analysis**: See `CI_PIPELINE_OPTIMIZATION_ANALYSIS.md` for
  optimization details
- **Demo Walkthrough**: See `/runBooks/Plan_Demo.md` for 20-minute presentation
  guide
- **Feature Roadmap**: See
  `/runBooks/GitLab-Features-Showcase-Recommendations.md`
- **Container Security**: See `/runBooks/ContainerSecurityVulnerabilities.md`

Last Update: December 2025
