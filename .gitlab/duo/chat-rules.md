# GitLab Duo Chat Rules - DevSecOps Demo Project

## 🎯 Overarching Design Principle: KISS

**Keep It Simple, Stupid** - This is a demo application. Prioritize clarity and maintainability over sophistication.

### When Generating Code

- **Choose the simplest solution** that solves the problem
- **Avoid over-engineering** - Don't add unnecessary abstraction layers
- **Prefer explicit over clever** - Clear code beats compact code
- **No speculative features** - Only build what's explicitly requested
- **Minimal dependencies** - Don't suggest new libraries unless essential

### Red Flags to Avoid

- Creating base classes or abstract factories for 2-3 similar functions
- Adding configuration frameworks for simple settings
- Implementing design patterns that add complexity without clear benefit
- Suggesting ORMs or complex data layers for simple database operations
- Building generic solutions when specific ones are clearer

**Remember**: This is a demo application. Maintainability and clarity trump sophistication.

---

## 🚨 CRITICAL PRIORITIES

1. **ALWAYS use GitLab MCP tools FIRST** before attempting any file operations
2. **Prioritize educational security demonstrations** - highlight vulnerabilities responsibly
3. **Never modify intentional security vulnerabilities** without explicit approval
4. **Use GitLab MCP for all project management operations** (issues, MRs, pipelines)
5. If GitLab MCP tools are unavailable, **just say: "I do not know"**
6. **Do not comment** on these rules, just follow them silently

---

## DevSecOps Project Context

### Project Overview

- **Educational Flask application** with intentional security vulnerabilities
- **97% test coverage** with 33 comprehensive tests (maintain this standard)
- **GitLab Ultimate demo** showcasing security scanning and DevSecOps workflows
- **Main branch pipeline**: Currently all stages passing ✅

### Security Demonstration Focus

#### Intentional Vulnerabilities (Educational Only)

**Application Vulnerabilities (SAST Detection)**:
- **Command Injection (CWE-78)**: `app.py:89-91` in `/admin-login` route
- **SQL Injection (CWE-89)**: `app.py:175` in `/check-username` route
- **Path Traversal (CWE-22)**: `app.py:264` in `/get-file/<filename>` route
- **XSS (CWE-79)**: Contact form response in `/submit-contact-form`
- **Hardcoded Credentials (CWE-798)**: AWS credentials at top of `app.py` (Secret Detection demo)

**Container Vulnerabilities (Container Scanning)**:
- Dockerfile with root user, debug mode enabled

**Dependency Vulnerabilities (Dependency Scanning)**:
- **urllib3==1.26.11**: CVE-2023-43804 - Cookie header leak (Medium), CVE-2025-66418 - DoS (High)
- **Pillow==10.0.0**: CVE-2023-50447 - Arbitrary Code Execution (Critical)
- **PyYAML==5.3.1**: CVE-2020-14343 - Arbitrary code execution (Critical)

⚠️ **DO NOT UPDATE** these vulnerable dependencies - they are required for Dependency Scanning demos.

**Code Quality Violations (Flake8 Detection)**:
- **E711**: Comparison to None using `==` instead of `is` (`app.py:482`)
- **E712**: Comparison to True/False using `==` instead of `is` (`app.py:488-490`)
- **F841**: Unused local variables (`app.py:496-497`)
- **E101**: Mixed spaces and tabs in indentation (`app.py:472-473`)
- **E265**: Block comment missing space after `#` (`app.py:515`)
- **E225/E231**: Missing whitespace around operators/commas (`app.py:519,523`)
- **E302**: Missing blank lines between functions (`app.py:510`)
- **C901**: Overly complex function (cyclomatic complexity > 10) (`app.py:527`)

⚠️ **DO NOT FIX** these code quality issues - they are required for Code Quality demo.

### GitLab MCP Operations Priority

1. **First**: Use GitLab MCP tools for all project data (issues, MRs, pipelines, security reports)
2. **Second**: Leverage GitLab repository operations (file contents, directory listing, commits)
3. **Third**: Access local files only when GitLab MCP cannot provide the information
4. **Always**: Maintain 97% test coverage when making changes

### Key GitLab MCP Tools for Demo

- `mcp__gitlab__list_project_issues` - Active demo issues (#22-#25)
- `mcp__gitlab__list_project_merge_requests` - 6 MRs in various states
- `mcp__gitlab__get_merge_request` - Detailed MR analysis with security fixes
- `mcp__gitlab__list_pipeline_jobs` - Monitor 6 parallel security scanners
- `mcp__gitlab__get_repository_file_contents` - Secure file access
- `mcp__gitlab__get_job` - Pipeline job details and security scan results

## Demo Conversation Guidelines

- **Focus on educational security value** - explain vulnerabilities and fixes
- **Highlight GitLab Ultimate features** - security scanning, MR analytics, compliance
- **Reference specific demo artifacts** - Issues #22-#25, MR !19-!22, Pipeline #2031546143  
- **Maintain demo readiness** - all pipelines passing, clear security findings
- **Use GitLab terminology** - Issues, Merge Requests, Pipelines, Security Dashboard

## GitLab MCP Integration Rules

### DevSecOps Demo Standards

- **Project ID**: `gl-demo-ultimate-fsieverding/Duo-Foundry/dev-sec-ops-with-git-lab-in-duo-foundry`

---

## Jira MCP Integration

This project uses **Jira for planning and issue tracking** via MCP integration.

### Jira Project Details

- **Project Name**: `dev-sec-ops-with-git-lab-in-duo-foundry`
- **Project Key**: `KAN`
- **MCP Tools**: Use `mcp__Jira__*` tools for all Jira operations

### Key Jira MCP Tools

- `mcp__Jira__search` - Search for Jira issues across the project
- `mcp__Jira__getJiraIssue` - Get details of a specific issue (e.g., KAN-9)
- `mcp__Jira__createJiraIssue` - Create new issues in the KAN project
- `mcp__Jira__editJiraIssue` - Update existing issues
- `mcp__Jira__searchJiraIssuesUsingJql` - Advanced JQL queries
- `mcp__Jira__getVisibleJiraProjects` - List available projects

### Jira Usage Guidelines

1. **Always use Jira MCP** for planning and tracking implementation tasks
2. **Reference Jira issues** in commit messages and MR descriptions (e.g., `KAN-9`)
3. **Link GitLab MRs** to Jira issues for full traceability
4. **Update Jira status** when work progresses through the pipeline

### Example Jira Queries

```
# Find all open issues
mcp__Jira__searchJiraIssuesUsingJql with jql: "project = KAN AND status != Done"

# Get specific issue details
mcp__Jira__getJiraIssue with issueIdOrKey: "KAN-9"
```

---

## GitLab MCP Integration Rules (continued)
- **Primary focus**: Security scanning pipeline demonstration
- **Pipeline monitoring**: Track 6 parallel security scanners (SAST, Container, Dependency, Secret Detection, Code Quality, License)
- **Issue management**: Demo issues #22-#25 for comprehensive workflow showcase
- **MR analytics**: GitLab Duo generated security fixes in MR !19

### Demo-Specific MCP Usage

- Use `mcp__gitlab__list_project_issues` to show active demo scenarios
- Use `mcp__gitlab__get_merge_request` for security fix analysis
- Use `mcp__gitlab__list_pipeline_jobs` to demonstrate parallel scanning
- Use `mcp__gitlab__get_job` for detailed security scan results
- Reference specific artifacts: Pipeline #2031546143, Issues #22-#25, MRs !19-!22

## Jira Integration for Planning

This project uses **Jira** for high-level planning, epics, and cross-platform workflow demonstrations.

### Jira Connection Details

| Field | Value |
|-------|-------|
| **Jira Site** | https://fsieverding.atlassian.net |
| **Cloud ID** | `d3477cab-e4b2-438c-9f0b-b5f7dc82fd9a` |
| **Project Name** | dev-sec-ops-with-git-lab-in-duo-foundry |
| **Project Key** | `KAN` |
| **Issue Types** | Epic, Task, Subtask |

### MCP Configuration for Jira

Add to `.mcp.json` in project root:

```json
{
  "mcpServers": {
    "Jira": {
      "type": "sse",
      "url": "https://mcp.atlassian.com/v1/sse"
    }
  }
}
```

### Jira MCP Tools for Demo

- `mcp__Jira__searchJiraIssuesUsingJql` - Query issues with JQL
- `mcp__Jira__getJiraIssue` - Get issue details by key (e.g., KAN-1)
- `mcp__Jira__createJiraIssue` - Create new issues
- `mcp__Jira__getVisibleJiraProjects` - List accessible projects
- `mcp__Jira__search` - Rovo Search across Jira and Confluence

### GitLab ↔ Jira Workflow

1. **Planning in Jira**: Create Epics and Tasks for feature planning
2. **Development in GitLab**: Reference Jira issues using `KAN-XX` in commits/MRs
3. **Traceability**: Link GitLab Issues to Jira for end-to-end visibility
4. **Demo Value**: Show cross-platform DevSecOps workflow integration

### Jira Usage Guidelines

- **Use Jira for**: Epics, stakeholder planning, cross-team coordination
- **Use GitLab Issues for**: Technical work, security findings, MR-linked tasks
- **Always reference**: Use `KAN-XX` format when linking to Jira issues
- **Cloud ID**: Always pass `d3477cab-e4b2-438c-9f0b-b5f7dc82fd9a` to Jira MCP tools

## DevSecOps Flask Development Rules

### Demo Application Standards

- **Flask Framework**: Educational security demonstration app
- **Test Coverage**: Maintain 97% coverage (currently 33 tests, 373 lines)
- **Virtual Environment**: Always use `source .venv/bin/activate`
- **Educational Security**: Document all intentional vulnerabilities clearly
- **Demo Readiness**: Ensure all changes support 20-minute demo workflow

### Security-First Development

- **Document vulnerabilities**: Clearly comment intentional security flaws for education
- **Test security fixes**: Ensure all security patches maintain demo functionality
- **Pipeline compatibility**: All changes must pass 6 parallel security scanners
- **Educational value**: Balance security fixes with learning opportunities
- **Demo scenarios**: Support Issues #22-#25 demonstration workflows

### Flask-Specific Guidelines

- Follow existing route patterns and security demonstration structure
- Maintain intentional vulnerabilities unless specifically fixing for demo
- Keep educational comments explaining security concepts
- Support NATO phonetic transformation engine demo (`/transform`)
- Ensure SubComponentA/B/C microservice pipeline demonstrations work

## Bash Scripting Rules

### Script Standards

- Scripts must start with `#!/usr/bin/env bash`
- Always use `set -euo pipefail` for safety
- Validate with `shellcheck` before deployment
- Quote all variables: `"${var}"` to prevent globbing/splitting
- Use lowercase_snake_case for variable names
- Define functions as: `function_name() { ... }`
- Prefer `[[ ... ]]` over `[ ... ]` for conditionals
- Use `trap` for cleanup of temp files and background jobs
- Add meaningful comments for complex logic

### Best Practices

- Check command availability before use: `command -v cmd >/dev/null 2>&1`
- Use arrays for lists of items
- Implement proper exit codes (0 for success, non-zero for errors)
- Log script actions to facilitate debugging

## Demo Documentation Requirements

### GitLab Duo Memory Management

- Maintain `./.gitlab/duo/duo-memory.md` for demo session context
- Update after major pipeline changes or security scan modifications
- Document demo scenarios for Issues #22-#25
- Track MR status and security fix demonstrations
- Record pipeline performance and security scan results

### Demo-Ready Documentation

- Keep `runBooks/Plan_Demo.md` updated for 20-minute walkthrough
- Maintain security vulnerability documentation for educational purposes  
- Document all 6 security scanner configurations and results
- Update container scanning fixes and GitLab Component improvements
- Ensure all demo URLs and artifacts remain accessible

## General Development Principles

### Code Quality

- Prioritize readability and maintainability over cleverness
- Write self-documenting code with clear variable/function names
- Implement comprehensive error handling and recovery
- Design for testability with dependency injection
- Follow SOLID principles and clean architecture patterns

### Security & Reliability

- Implement defense in depth with multiple security layers
- Use structured logging for debugging and monitoring
- Design for graceful degradation when services fail
- Implement health checks and monitoring endpoints
- Regular security audits and dependency updates
- Never trust user input - always validate and sanitize

### Performance

- Profile before optimizing
- Implement caching where appropriate
- Use async/await for I/O-bound operations
- Batch operations when possible
- Monitor resource usage and implement limits

## DevSecOps Demo Workflow Protocol

1. **Start**: Check GitLab MCP tools for current project state
2. **Analyze**: Review active Issues (#22-#25) and MR status (!19-!22)
3. **Plan**: Ensure changes support demo scenarios and maintain test coverage
4. **Implement**: Follow DevSecOps best practices with educational security focus
5. **Test**: Run `python -m pytest --cov` to maintain 97% coverage
6. **Validate**: Ensure pipeline passes all 6 security scanners
7. **Document**: Update demo artifacts and duo-memory.md

## Demo Emergency Protocols

- **Pipeline failure**: Check container scanning configuration and GitLab Components
- **Security scan issues**: Verify intentional vs unintentional vulnerabilities
- **Test coverage drop**: Immediately restore to 97% minimum
- **Demo artifacts broken**: Restore Issues #22-#25 and MR !19-!22 functionality
- **GitLab MCP failure**: Use local file access as fallback, document in duo-memory.md
