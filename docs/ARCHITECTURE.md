# Architecture Overview

## Layers

1. Prompt layer
- Located in `prompts/`
- Defines investigation and coding workflows

2. Knowledge layer
- Located in `knowledge/`
- Stores reusable facts, hypotheses, and validation playbooks

3. Execution layer
- `scripts/` for direct data access and routing
- `mcp/bridge-router.py` for MCP tool entry points

4. Integration layer
- VS Code settings/tasks and MCP server configuration

## Request flow

1. Prompt receives user request
2. Prompt reads relevant knowledge baseline
3. Prompt calls MCP tools (preferred)
4. MCP bridge routes to scripts
5. Scripts fetch data from Jira/Confluence/GitHub/local git
6. Prompt builds evidence-based output

## Maintainability principles

- MCP-first interface stability
- Shared helpers for repeated script logic
- Knowledge-prompt separation for reuse
- Additive structure for future domains
