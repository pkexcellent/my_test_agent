# Workflow Notes

This document is the place to describe how the agent should operate once real skills and MCP servers are added.

## Current design goals

- Make review and triage runs reproducible.
- Keep prompts separate from implementation.
- Make it obvious where to add future integrations.

## Planned expansion areas

- Skill discovery and routing
- MCP server registration
- Review checklist templates
- Issue analysis playbooks

## Data source flow

1. Query Confluence via the dedicated wiki script/skill.
2. Query Jira via the dedicated Jira script/skill.
3. Query private GitHub via API token (supports GitHub Enterprise host override).
4. If remote GitHub fails, route automatically to local clone reads.
5. Optionally call the unified MCP bridge wrapper for one-tool routing.

## Current endpoints

- Confluence: `https://freewheel.atlassian.net/wiki`
- Jira: `https://jira.freewheel.tv`
- GitHub Enterprise: `https://github.freewheel.tv`

## Required environment variables

- `ATLASSIAN_WIKI_BASE_URL`
- `ATLASSIAN_JIRA_BASE_URL`
- `ATLASSIAN_AUTH_MODE`
- `ATLASSIAN_EMAIL` (when auth mode is `basic`)
- `ATLASSIAN_API_TOKEN`
- Optional wiki-specific overrides:
  - `ATLASSIAN_WIKI_AUTH_MODE`
  - `ATLASSIAN_WIKI_EMAIL`
  - `ATLASSIAN_WIKI_API_TOKEN`
- Optional Jira-specific overrides:
  - `ATLASSIAN_JIRA_AUTH_MODE`
  - `ATLASSIAN_JIRA_EMAIL`
  - `ATLASSIAN_JIRA_API_TOKEN`
- Optional `JIRA_API_VERSION` (default `2`)
- `GITHUB_TOKEN`
- Optional `GITHUB_HOST` (default `github.freewheel.tv`)
- Optional `GITHUB_API_BASE`
- Optional `LOCAL_GIT_FALLBACK_REPO`
