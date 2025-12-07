# GitLab Duo MCP Configuration

> **BETA Feature**: MCP support in GitLab Duo Agent Platform is currently in Beta (GA: GitLab 18.3+)

## Overview

This directory contains Model Context Protocol (MCP) server configurations for GitLab Duo Agent Platform. MCP enables GitLab Duo Chat (Agentic) and the Software Development Flow to connect with external tools and data sources.

## Configuration Files

| File | Scope | Purpose |
|------|-------|---------|
| `mcp.json` | Workspace (this project) | Project-specific tools |
| `~/.gitlab/duo/mcp.json` | User (global) | Personal tools across all workspaces |

**Priority**: Workspace configuration overrides user configuration for the same server.

## Prerequisites

### IDE Requirements

- **VSCodium/VS Code**: GitLab Workflow extension v6.35.6+ (full MCP support)
- **JetBrains**: GitLab Duo plugin with MCP support

### GitLab Requirements

1. GitLab Premium/Ultimate with Duo Core, Pro, or Enterprise add-on
2. MCP enabled at group level: **Settings > GitLab Duo > Model Context Protocol**

## Configured MCP Servers

### External Services

| Server | Type | Purpose | Docs |
|--------|------|---------|------|
| **Atlassian (Jira/Confluence)** | SSE | Issue tracking & documentation | [Atlassian MCP](https://developer.atlassian.com/mcp) |
| **Sentry** | HTTP | Error monitoring & APM | [Sentry MCP](https://docs.sentry.io/mcp) |
| **SonarQube** | stdio/Docker | Code quality & security analysis | [SonarQube](https://docs.sonarqube.org) |
| **Context7** | stdio | Up-to-date library documentation | [Context7](https://github.com/upstash/context7) |

### Local Services

| Server | Type | Purpose |
|--------|------|---------|
| **Knowledge Graph** | SSE | Code intelligence & navigation |
| **Memory** | stdio | Persistent context across sessions |
| **flag-master** | stdio | Feature flag management (workshop) |

## Environment Variables

**⚠️ SECURITY**: Never commit secrets to version control!

All environment variables are configured in a single `.env` file at the project root:

```bash
# Setup
source .env && source .venv/bin/activate && flask run
```

Required variables in `.env`:

- `CONTEXT7_API_KEY` - Library documentation (<https://context7.com/dashboard>)
- `SONARQUBE_TOKEN` - Code quality (<https://sonarcloud.io/account/security>)
- `SENTRY_DSN` - Error monitoring (pre-configured)

See `.env` file for all available options.

## Version Pinning Strategy

All npm-based MCP servers use pinned versions for stability:

| Package | Pinned Version | Update Frequency |
|---------|---------------|------------------|
| `@upstash/context7-mcp` | 1.0.31 | Monthly review |
| `@modelcontextprotocol/server-memory` | 2025.11.25 | Quarterly review |

**Update Process**:

1. Check for updates: `npm outdated -g @upstash/context7-mcp`
2. Test in development first
3. Update version in `mcp.json`
4. Restart IDE/Language Server

## Tool Approval

MCP tools require approval before use. Configuration options:

```json
{
  "approvedTools": true,           // Auto-approve ALL tools (trusted servers only)
  "approvedTools": ["tool1"],      // Approve specific tools
  // omit field                    // Manual approval each session (default)
}
```

**Recommendation**: Use explicit tool lists for external services.

## Troubleshooting

### View MCP Server Status

In VS Code/VSCodium:

1. Open Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`)
2. Run: `GitLab: Show MCP Dashboard`

### Common Issues

| Issue | Solution |
|-------|----------|
| `ENOENT` error | Use absolute paths for commands, or ensure command is in PATH |
| Server not connecting | Check if service is running (e.g., Knowledge Graph on port 27495) |
| Tools not appearing | Restart IDE after config changes |
| Authentication failures | Verify environment variables are set |

### Logs Location

- **macOS**: `~/Library/Logs/GitLab/gitlab-lsp.log`
- **Linux**: `~/.local/share/gitlab/logs/`
- **Windows**: `%APPDATA%\GitLab\logs\`

## Usage Examples

### Agentic Chat with MCP

```
@duo Search for open bugs in Jira project DEMO
@duo What's the code quality status in SonarQube?
@duo Show me the React Router documentation using context7
```

### Software Development Flow

MCP tools are automatically available during workflow execution. The agent will request tool approval as needed.

## Adding New Servers

1. Add configuration to `mcp.json`:

   ```json
   "server-name": {
     "type": "stdio|http|sse",
     "command": "npx",
     "args": ["-y", "package-name@version"],
     "approvedTools": ["tool1", "tool2"]
   }
   ```

2. Restart IDE

3. Verify: Run `GitLab: Show MCP Dashboard`

## Security Considerations

- ✅ Use environment variables for all secrets
- ✅ Pin package versions to prevent supply chain attacks
- ✅ Use explicit `approvedTools` lists for untrusted servers
- ✅ Review MCP server source code before adding
- ❌ Never commit API keys or tokens
- ❌ Avoid `approvedTools: true` for external services

## MCP Server Health Check Prompts

These prompts work with **any project** - they auto-discover all active MCP servers without reading config files.

### Comprehensive Health Check

Use this prompt with Claude Code or GitLab Duo for a full audit:

````prompt
Perform a comprehensive health check of all active MCP servers.

## Discovery Phase
1. Enumerate ALL available MCP tools from your current session
2. Group tools by their server prefix (e.g., mcp__GitLab-Unofficial__, mcp__memory__, mcp__context7__)
3. For each server, list all available tools with their parameter signatures

## Testing Phase
For each discovered server, execute safe READ-ONLY test calls:

### Test Strategy by Server Type:
- **GitLab/GitHub**: get_user (no params), list_projects (limit: 1)
- **Jira/Atlassian**: getAccessibleAtlassianResources, getVisibleJiraProjects
- **Memory/Knowledge**: read_graph, list_projects, search_nodes (query: "test")
- **Context7**: resolve-library-id (libraryName: "react")
- **Sentry**: get_project (if project known)
- **File/Desktop**: list_directory or get_config
- **Generic**: Try parameter-less tools first, then minimal-parameter variants

### For Each Tool Test:
- Record: tool name, parameters used, success/failure, response time, error message (if any)
- Skip tools that require write operations (create_, update_, delete_, edit_, write_)

## Report Format

Generate this exact format:

# MCP Server Health Check Report
**Generated**: [timestamp]
**Environment**: [project name if detectable]

## Summary
| Server | Tools Available | Tools Tested | Passed | Failed | Status |
|--------|-----------------|--------------|--------|--------|--------|

## Detailed Results

### [Server Name]
**Connection**: ✅ Connected / ❌ Disconnected
**Tools**: [count]

| Tool | Test Call | Result | Time | Notes |
|------|-----------|--------|------|-------|

### Issues Detected
- List specific failures with error messages
- Note any timeouts (>5s response time)
- Flag authentication issues

### Recommendations
- Actionable fixes for each issue
- Missing environment variables
- Server configuration problems

---
CRITICAL RULES:
- NEVER execute create, update, delete, write, or mutation operations
- Use minimal/empty parameters where possible
- If a tool requires specific IDs, skip it or note "requires project context"
- Continue testing other servers if one fails
````

### Quick Health Check

For a rapid status overview:

```
Quick MCP health check: List all mcp__* tools grouped by server.
For each server, run ONE safe read-only call and report:
| Server | Tool Count | Test Result | Notes |
Summarize: total servers, working, failed, and top issues.
```

### Single Server Deep Dive

Test a specific server thoroughly:

```
Deep dive health check for [SERVER_NAME] MCP server.
1. List ALL tools for this server with descriptions
2. Test each read-only tool with example calls
3. Report: tool coverage, response times, any errors
4. Suggest optimal tool combinations for common tasks
```

## Related Documentation

- [GitLab MCP Clients](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients/)
- [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/)
- [Knowledge Graph MCP Tools](https://gitlab-org.gitlab.io/rust/knowledge-graph/mcp/tools/)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)

## Maintainer

Falko Sieverding - GitLab Solution Architect  
Last Updated: December 2025
