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
- `CONTEXT7_API_KEY` - Library documentation (https://context7.com/dashboard)
- `SONARQUBE_TOKEN` - Code quality (https://sonarcloud.io/account/security)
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

## MCP Server Health Check Prompt

Use this prompt with Claude Code or GitLab Duo to audit all active MCP servers:

```
Discover and test all active MCP servers. For each server:

1. **Identify**: List server name and all available tools with brief descriptions
2. **Test**: Execute a safe, read-only test call for each tool (minimal parameters)
3. **Measure**: Note response time and success/failure status

Generate a status report in this format:

## MCP Server Status Report

| Server | Tools | Status | Response Time |
|--------|-------|--------|---------------|

### Detailed Results

For each server:
- **Server**: [name]
- **Tools**: [tool_name - description]
- **Test Results**: [tool → success/fail (time)]

### Issues Found
- List any failures, timeouts, or warnings

### Recommendations
- Suggested fixes for any problems detected

IMPORTANT: Use only non-destructive read operations. Do not create, modify, or delete any data.
```

### Quick Health Check (Minimal)

For a faster check, use this condensed prompt:

```
List all MCP servers with their tools. Test each with a safe read-only call.
Output: | Server | Tools Count | Status | Notes |
Then summarize: working, failed, recommendations.
```

## Related Documentation

- [GitLab MCP Clients](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients/)
- [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/)
- [Knowledge Graph MCP Tools](https://gitlab-org.gitlab.io/rust/knowledge-graph/mcp/tools/)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)

## Maintainer

Falko Sieverding - GitLab Solution Architect  
Last Updated: December 2025
