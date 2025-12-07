# Jira Issues Creation Guide
## GitLab to Jira Issue Migration

This document contains all the open GitLab issues formatted for creation in Jira. Each issue includes the necessary fields and detailed descriptions.

---

## Issue 1: Dark Mode Toggle Implementation

**Jira Fields:**
- **Summary**: Dark mode test - Enable Dark Mode Toggle
- **Issue Type**: Story
- **Priority**: Medium
- **Project**: DEMO
- **GitLab Reference**: #36

**Description:**
```
GitLab Issue Reference: #36
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/36

Enable Dark Mode Toggle

Add a toggle switch to enable/disable dark mode across the application.

Expected Behavior:
- Users should be able to switch between light and dark mode
- The toggle state should persist across sessions
- UI elements should update immediately when toggled

Technical Requirements:
- Add dark mode color scheme/theme
- Implement toggle component
- Store user preference in local storage
- Add theme context/provider for app-wide state management

Additional Notes:
- Consider adding system theme detection as default setting
- Ensure proper contrast ratios for accessibility
- Include smooth transition animation between modes

Status: Open
Created: 2025-10-07T08:58:39.004Z
Assignee: fsieverding
```

---

## Issue 2: GitLab Package Registry Implementation

**Jira Fields:**
- **Summary**: Enable GitLab Package Registry for PyPI Package Publishing
- **Issue Type**: Story
- **Priority**: High
- **Project**: DEMO
- **GitLab Reference**: #35

**Description:**
```
GitLab Issue Reference: #35
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/35

Overview: Enable the commented-out code in deploy:package job to showcase GitLab's Package Registry capabilities for Python packages.

Current State: The deploy:package job currently just echoes a message. The real implementation is commented out.

Proposed Implementation:
1. Uncomment and Enable Real Package Upload
2. Verify Project Packaging Setup
3. Add Package Version Management

Benefits for Demo:
- Package Registry Showcase: Demonstrates GitLab's PyPI-compatible package hosting
- Artifact Management: Shows how to publish and version Python packages
- CI/CD Integration: Automated package publishing on main branch and tags
- Private Package Hosting: Alternative to public PyPI for internal packages

Acceptance Criteria:
- Package builds successfully with python -m build
- Package uploads to GitLab Package Registry
- Package is visible in Project > Deploy > Package Registry
- Package can be installed with pip install --index-url https://... package-name
- Job runs on main branch commits and git tags
- Pip caching enabled for faster builds

Demo Value: ⭐⭐⭐⭐⭐ (Highest Priority)
Estimated Effort: ~20 minutes

Status: Open
Created: 2025-10-05T14:13:33.805Z
Labels: ci-cd, demo, enhancement, package-registry, priority::high
```

---

## Issue 3: Critical Security - OS Command Injection

**Jira Fields:**
- **Summary**: Remediate OS Command Injection Vulnerability Detected by GitLab Security Scanner
- **Issue Type**: Bug
- **Priority**: Critical
- **Project**: DEMO
- **GitLab Reference**: #33

**Description:**
```
GitLab Issue Reference: #33
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/33

Security Vulnerability Detection

Source: GitLab Security Vulnerability Report - automatically detected by GitLab's security scanning tools (SAST).

Vulnerability Details:
- Type: Improper neutralization of special elements used in an OS Command ('OS Command Injection')
- CWE: CWE-78
- Severity: High
- Location: app.py - Admin login functionality

Description: The application was found with instances where user input is unsafely passed to subprocess.run() or related functions, which can lead to command injection vulnerabilities.

Security Impact:
- Confidentiality: HIGH - Attacker can read sensitive files
- Integrity: HIGH - Attacker can modify system files
- Availability: HIGH - Attacker can crash the system
- Attack Vector: Network
- Attack Complexity: Low

Remediation Approach: To fix command injection vulnerabilities, user input should never be passed directly to subprocess functions that execute system commands. Instead, use the subprocess module's argument list feature.

Acceptance Criteria:
- Remove all instances of shell=True with user input
- Replace string-based commands with list-based arguments
- GitLab security scan shows vulnerability as resolved
- All tests pass with secure implementation
- Code review confirms secure patterns

Status: Open
Created: 2025-10-04T14:59:28.091Z
Labels: gitlab-duo, python, sast, security, vulnerability, workflow::in dev
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 4: CI/CD Pipeline Modernization

**Jira Fields:**
- **Summary**: Convert CI/CD Pipeline Configuration to GitLab CI Format
- **Issue Type**: Story
- **Priority**: Medium
- **Project**: DEMO
- **GitLab Reference**: #32

**Description:**
```
GitLab Issue Reference: #32
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/32

Overview: Convert the project's CI/CD pipeline configuration to modern GitLab CI format and best practices.

Background: The current pipeline configuration may need updates to leverage GitLab's latest CI/CD features and GitLab Duo Workflow automation capabilities.

Requirements:

Configuration Updates:
- Review and update .gitlab-ci.yml structure
- Implement GitLab CI best practices
- Ensure compatibility with GitLab Duo Workflows
- Optimize pipeline stages and job dependencies

Features to Leverage:
- Modern GitLab CI syntax
- Component-based pipeline configuration
- Parallel job execution where applicable
- Proper artifact management
- Cache configuration for faster builds

Acceptance Criteria:
- Pipeline configuration follows GitLab CI best practices
- All jobs execute successfully
- Pipeline is optimized for performance
- Compatible with GitLab Duo Workflow features
- Documentation updated if needed

Benefits:
- Better maintainability
- Improved pipeline performance
- GitLab Duo integration
- Modern CI/CD patterns

Status: Open
Created: 2025-10-04T14:59:00.918Z
Labels: automation, ci-cd, enhancement, gitlab-duo, pipeline, workflow::in dev
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 5: Critical Security - Command Injection (SCRUM-20)

**Jira Fields:**
- **Summary**: Fix Command Injection Vulnerability in Admin Login (SCRUM-20)
- **Issue Type**: Bug
- **Priority**: Critical
- **Project**: DEMO
- **GitLab Reference**: #31

**Description:**
```
GitLab Issue Reference: #31
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/31

Security Issue: Command Injection Vulnerability (CWE-78)

External Reference: Jira Issue: SCRUM-20

Problem Description: The /admin-login route contains a command injection vulnerability where user input is directly used in a shell command via subprocess.check_output(command, shell=True). This allows potential attackers to execute arbitrary system commands.

Vulnerability Details:
- Type: Command Injection (CWE-78)
- Severity: BLOCKER
- SonarQube Rule: pythonsecurity:S2076
- Location: app.py line 89-91

Vulnerable Code:
command = f"grep '{submitted_username}:{submitted_password}' /app/users.txt"
result = subprocess.check_output(command, shell=True).decode('utf-8')

Security Impact:
- Allows arbitrary command execution on the server
- Can lead to complete system compromise
- Enables data exfiltration and lateral movement

Remediation Required:
- Replace shell=True with shell=False
- Use proper argument list instead of string concatenation
- Eliminate shell command injection vectors

Acceptance Criteria:
- Remove shell=True from subprocess calls
- Use list-based arguments for subprocess
- All security tests pass
- No regression in functionality
- SonarQube rule no longer triggers

Status: Open
Created: 2025-10-04T14:58:16.085Z
Labels: blocker, python, sast, security, vulnerability, workflow::ready for development
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 6: Security Policy Demo Enhancement

**Jira Fields:**
- **Summary**: Add Security Vulnerabilities via MR to Demonstrate Security Policies
- **Issue Type**: Story
- **Priority**: Medium
- **Project**: DEMO
- **GitLab Reference**: #30

**Description:**
```
GitLab Issue Reference: #30
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/30

Objective: Add intentional security vulnerabilities through a merge request to demonstrate GitLab's security policy enforcement capabilities.

Background: This demo application showcases DevSecOps workflows. To effectively demonstrate security policies, we need to introduce vulnerabilities that will be caught by GitLab's security scanning tools.

Proposed Vulnerabilities to Add:

1. Dependency Vulnerabilities:
- Add outdated packages with known CVEs to requirements.txt
- Examples: older versions of Flask, requests, or other common libraries with published vulnerabilities

2. Secret Detection Triggers:
- Accidentally commit API keys or tokens in configuration files
- Add hardcoded credentials in code comments or environment examples

3. SAST-Detectable Issues:
- SQL injection patterns (additional to existing ones)
- Insecure deserialization vulnerabilities
- Weak cryptography usage

4. Container Security Issues:
- Use vulnerable base image versions
- Add packages with known container vulnerabilities

Security Policy Demo Scenarios:
This MR will enable demonstration of:
- Scan Result Policies: Block MRs with critical vulnerabilities
- Merge Request Approval Policies: Require security team approval for high-risk changes
- Vulnerability Management: Track and remediate discovered issues
- Policy Compliance: Show how security policies prevent vulnerable code from merging

Acceptance Criteria:
- Create merge request with intentional vulnerabilities
- Verify security scanners detect the issues
- Document which policies are triggered
- MR should be blocked/require approval based on configured policies
- Create remediation plan for demo walkthrough

Status: Open
Created: 2025-10-03T10:44:56.489Z
Labels: demo, educational, security, vulnerabilities, vulnerability, workflow::in dev
Milestone: Release Version 2.0
Assignee: fsieverding

Note: ⚠️ Educational Purpose Only - All vulnerabilities are intentional for demonstration purposes and will be tracked. This is NOT production code.
```

---

## Issue 7: Code Quality Pipeline Fix

**Jira Fields:**
- **Summary**: Fix Flake8 Code Quality Violations Causing CI Pipeline Failures
- **Issue Type**: Bug
- **Priority**: High
- **Project**: DEMO
- **GitLab Reference**: #29

**Description:**
```
GitLab Issue Reference: #29
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/29

Problem Description: The flake8 code quality job in our CI pipeline is consistently failing with exit code 1, indicating multiple code quality violations across the Python codebase. This is blocking our DevSecOps pipeline and preventing proper code quality assessment.

Current Status:
- Job: flake8 (Job ID: 11335182050)
- Status: Failed (allowed to fail)
- Command: flake8 --format gl-codeclimate --exclude .venv --output-file gl-code-quality-report.json
- Impact: Code quality report is empty, pipeline shows warnings

Issues Identified:

1. Duplicate Function Definitions (HIGH PRIORITY)
- File: test/test_route.py
- Error: F811 - redefinition of unused 'test_home_page'

2. Bare Exception Handling (HIGH PRIORITY)
- File: fuzz.py
- Error: E722 - do not use bare 'except'

3. Blank Line Violations (MEDIUM PRIORITY)
- Files: app.py, SubComponentA/api_validator.py, SubComponentB/data_processor.py, SubComponentC/security_scanner.py
- Errors: E302, E303, E305 - Expected blank lines issues

4. Import Organization Issues (MEDIUM PRIORITY)
- Multiple Python files
- Errors: E401, F401 - Multiple imports on one line, unused imports

5. Line Length Violations (MEDIUM PRIORITY)
- Multiple Python files
- Error: E501 - Line too long (>79 characters)

6. Whitespace Issues (LOW PRIORITY)
- Multiple Python files
- Errors: W291, W293 - Trailing whitespace

Acceptance Criteria:
- Flake8 job passes without errors (exit code 0)
- gl-code-quality-report.json contains valid quality metrics
- All Python files follow PEP 8 standards
- No duplicate function definitions
- Proper exception handling (no bare except clauses)
- Consistent code formatting across the project

Priority: High - This is blocking our CI pipeline and preventing proper code quality assessment in our DevSecOps workflow.

Status: Open
Created: 2025-09-15T12:33:05.252Z
Labels: bug, ci-cd, code-quality, flake8, python, workflow::ready for development
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 8: Educational Security Vulnerabilities

**Jira Fields:**
- **Summary**: Add Additional Educational Security Vulnerabilities for Demo Enhancement
- **Issue Type**: Story
- **Priority**: Medium
- **Project**: DEMO
- **GitLab Reference**: #28

**Description:**
```
GitLab Issue Reference: #28
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/28

Overview: Enhance the DevSecOps demo application by adding more educational security vulnerabilities to provide a comprehensive security testing playground for GitLab's security scanning capabilities.

Current Vulnerabilities (Already Implemented):
- Command Injection (CWE-78) - /admin-login route
- SQL Injection (CWE-89) - /check-username route
- Path Traversal (CWE-22) - /get-file/<filename> route
- XSS - /submit-contact-form route
- Container Security Issues - Dockerfile vulnerabilities

Proposed Additional Vulnerabilities:

High Priority:
1. Server-Side Request Forgery (SSRF) - CWE-918
   - New route: /fetch-url
   - Allows fetching arbitrary URLs without validation
   - Demonstrates internal service access risks

2. Information Disclosure - CWE-200
   - New route: /debug-info
   - Exposes environment variables and system information
   - Easy to implement, high demo value

3. Insecure Deserialization - CWE-502
   - New route: /load-data
   - Unsafe pickle deserialization
   - Critical severity vulnerability

Medium Priority:
4. XML External Entity (XXE) - CWE-611
   - New route: /parse-xml
   - Unsafe XML parsing with external entities
   - Classic vulnerability with good learning value

5. Insecure Direct Object Reference (IDOR) - CWE-639
   - New route: /user/<user_id>
   - Missing authorization checks
   - Common web application vulnerability

6. Race Condition - CWE-362
   - New route: /increment-counter
   - File-based counter with race condition
   - Demonstrates concurrency issues

Implementation Requirements:
- Maintain educational focus with clear vulnerability documentation
- Add comprehensive comments explaining each vulnerability
- Ensure all vulnerabilities are detectable by GitLab security scanners
- Update tests to maintain 97%+ coverage
- Add vulnerability documentation to runbooks

Acceptance Criteria:
- All 6 additional vulnerabilities implemented
- Each vulnerability properly documented with CWE references
- Tests updated with new route coverage
- Pipeline security scans detect new vulnerabilities
- Demo documentation updated

Status: Open
Created: 2025-09-10T13:20:26.115Z
Labels: educational, enhancement, security-demo, vulnerabilities, workflow::in review
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 9: Critical Security - Personal Access Token

**Jira Fields:**
- **Summary**: Investigate vulnerability: GitLab personal access token
- **Issue Type**: Bug
- **Priority**: Critical
- **Project**: DEMO
- **GitLab Reference**: #27
- **Security Level**: Confidential

**Description:**
```
GitLab Issue Reference: #27
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/27

Issue created from vulnerability: 218390790

Description: A GitLab personal access token was identified. Personal access tokens can be used to access GitLab services as the user who created them. In most cases these tokens are given read-write access to all repositories. A malicious actor with access to this token can execute functionality on behalf of the user with the given permissions of the token.

Security Details:
- Severity: critical
- Location: gl-secret-detection-report.json:59
- Scanner: Gitleaks
- Identifiers: Gitleaks rule ID gitlab_personal_access_token

Remediation Steps:
To regenerate a personal access token:
1. Sign in to your GitLab account and access: https://gitlab.com/-/profile/preferences
2. In the "User settings" left-hand side menu, select "Access tokens"
3. Find the access token that was identified in the "Active personal access tokens" table
4. Note the permissions that were assigned to this token
5. Select the trash icon in the "Action" column of the token
6. When prompted, select "Revoke"

Reference: For general guidance on handling security incidents with regards to leaked keys, please see the GitLab documentation on Credential exposure to the internet.

Status: Open
Created: 2025-09-09T10:48:36.772Z
Labels: workflow::ready for development
Milestone: Release Version 2.0
Assignee: fsieverding
Confidential: Yes
```

---

## Issue 10: Multi-Factor Authentication Implementation

**Jira Fields:**
- **Summary**: Demo: Implement Multi-Factor Authentication (MFA)
- **Issue Type**: Story
- **Priority**: Medium
- **Project**: DEMO
- **GitLab Reference**: #23

**Description:**
```
GitLab Issue Reference: #23
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/23

Overview: Enhance application security by implementing multi-factor authentication for user accounts.

Business Value:
- Reduces account compromise risk by 99.9%
- Meets compliance requirements (SOC2, ISO 27001)
- Builds customer trust in our security posture

Technical Requirements:

Phase 1: TOTP Implementation:
- Integrate PyOTP library for TOTP generation
- Add QR code generation for authenticator apps
- Create backup codes system
- Update user model with MFA fields

Phase 2: User Experience:
- Design MFA enrollment flow
- Create MFA verification page
- Implement "Remember this device" option
- Add MFA status to user profile

Phase 3: Administration:
- Admin override capabilities
- MFA enforcement policies
- Audit logging for MFA events
- Recovery procedures

Security Considerations:
- Store recovery codes hashed (bcrypt)
- Rate limit verification attempts
- Secure session management after MFA
- Time-window validation for TOTP

Acceptance Criteria:
- Users can enable/disable MFA
- Support for Google Authenticator, Authy, etc.
- Recovery process without phone access
- Admin can enforce MFA for specific roles
- All MFA events logged for audit
- Performance impact < 100ms

Definition of Done:
- Unit tests coverage > 90%
- Security review completed
- Documentation updated
- Accessibility standards met (WCAG 2.1 AA)
- Deployed to staging environment

Estimated Effort:
- Backend Development: 3 days
- Frontend Development: 2 days
- Testing & Security Review: 2 days
- Documentation: 1 day
- Total: ~8 days

Status: Open
Created: 2025-09-09T09:26:01.452Z
Labels: backend, demo, enhancement, security, workflow::ready for development
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Issue 11: Container Scanning Pipeline Fix

**Jira Fields:**
- **Summary**: Fix Container Scanning Pipeline Error - Invalid Image Name
- **Issue Type**: Bug
- **Priority**: High
- **Project**: DEMO
- **GitLab Reference**: #22

**Description:**
```
GitLab Issue Reference: #22
GitLab URL: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/issues/22

Problem Description: The GitLab CI pipeline is failing due to an error in the container scanning configuration. On line 67 of .gitlab-ci.yml, the cs_image parameter contains a typo:

cs_image: 'Eooror-o1' # $CS_IMAGE_NAME

This hardcoded typo 'Eooror-o1' should be replaced with the actual variable $CS_IMAGE_NAME which contains the proper image reference.

Impact:
- Container scanning jobs are failing
- Pipeline cannot complete successfully
- Security scanning is not working properly

Solution: Replace the typo with the correct variable reference:
cs_image: $CS_IMAGE_NAME

Acceptance Criteria:
- Fix the typo in .gitlab-ci.yml line 67
- Container scanning job runs successfully
- Pipeline completes without errors
- Security scanning produces expected results

Files to Modify:
- .gitlab-ci.yml (line 67)

Status: Open
Created: 2025-09-09T09:24:31.148Z
Labels: bug, container-scanning, pipeline, workflow::in review
Milestone: Release Version 2.0
Assignee: fsieverding
```

---

## Summary

**Total Issues to Create**: 11
**Priority Breakdown**:
- Critical: 3 issues (Security vulnerabilities)
- High: 3 issues (Pipeline fixes, code quality)
- Medium: 5 issues (Features, enhancements)

**Issue Types**:
- Bug: 5 issues
- Story: 6 issues

**Key Themes**:
- Security vulnerabilities and remediation (5 issues)
- CI/CD pipeline improvements (3 issues)
- Feature enhancements (3 issues)

**Next Steps**:
1. Create these issues in your Jira project using the provided summaries and descriptions
2. Assign appropriate teams/individuals
3. Set up proper linking between GitLab and Jira issues
4. Configure any necessary automation between the systems

Each issue includes the original GitLab reference for traceability and comprehensive descriptions to maintain context during the migration.