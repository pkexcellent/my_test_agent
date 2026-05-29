# Copilot Instructions

This project is focused on agent-driven daily code review and issue analysis.

## Data access policy

- Prefer MCP servers when available and stable.
- Use token-based direct API scripts when no suitable MCP exists.
- Never hardcode secrets in repository files.
- Read from local git clones when remote access is unavailable.

## Skill routing priority

1. Atlassian skill for wiki and Jira context.
2. GitHub skill for private repository context.
3. Local git fallback skill if remote GitHub access fails.
