## The GitLab Directory

This directory contains GitLab-specific configuration files that drive the software development lifecycle from idea to production.

### Directory Structure

```
.gitlab/
├── ci/                          # CI/CD configuration fragments
│   ├── iac.yml                  # Infrastructure as Code jobs
│   ├── manual-deploy.yml        # Manual deployment triggers
│   ├── none.yml                 # Empty placeholder
│   └── refresh.yml              # Cache/artifact refresh jobs
├── duo/                         # GitLab Duo AI configuration
│   ├── README.md                # MCP configuration documentation
│   ├── chat-rules.md            # Duo Chat behavior rules
│   ├── duo-memory.md            # Duo persistent memory
│   ├── flows/claude.yaml        # Duo Workflow definitions
│   ├── mcp.json                 # MCP server configuration
│   ├── MCP_SETUP.md             # MCP setup documentation (legacy)
│   └── mr-review-instructions.yaml  # MR review AI instructions
├── issue_templates/             # Issue creation templates
│   ├── Bug.md                   # Bug report template
│   └── Default.md               # Default feature request template
├── merge_request_templates/     # MR creation templates
│   ├── Bug_Fix.md               # Bug fix MR template
│   ├── Default.md               # General MR template
│   ├── Documentation.md         # Documentation MR template
│   └── Feature.md               # Feature MR template
├── sast-ruleset.toml            # SAST scanner configuration
└── secret-detection-ruleset.toml  # Secret detection rules
```

### Key Files

| File | Purpose |
|------|---------|
| `sast-ruleset.toml` | Customizes SAST scanner rules for intentional demo vulnerabilities |
| `secret-detection-ruleset.toml` | Configures secret detection exclusions |
| `duo/README.md` | MCP server configuration guide |
| `duo/chat-rules.md` | Defines GitLab Duo Chat behavior for this project |
| `duo/mr-review-instructions.yaml` | AI-powered MR review guidelines |

### Resources

- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
- [Issue Templates](https://docs.gitlab.com/ee/user/project/description_templates.html)
- [GitLab Duo Documentation](https://docs.gitlab.com/ee/user/gitlab_duo/)
- [Security Scanner Configuration](https://docs.gitlab.com/ee/user/application_security/sast/#customize-rulesets)
