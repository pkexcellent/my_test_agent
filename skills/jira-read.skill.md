# Skill: Jira Reader

## Purpose

Fetch Jira issue and JQL data independently of Confluence wiki.

## Access mode

- Preferred: MCP route via `jira_issue` and `jira_jql`.
- Direct: Jira REST API via dedicated script.

## Required environment variables

- `ATLASSIAN_JIRA_BASE_URL` (current: `https://jira.freewheel.tv`)
- `ATLASSIAN_JIRA_AUTH_MODE` (`basic` or `bearer`, optional)
- `ATLASSIAN_JIRA_EMAIL` (required for `basic`, optional override)
- `ATLASSIAN_JIRA_API_TOKEN` (optional override)
- Optional `JIRA_API_VERSION` (default `2`)

Fallback to global auth vars if service-specific vars are not set:

- `ATLASSIAN_AUTH_MODE`
- `ATLASSIAN_EMAIL`
- `ATLASSIAN_API_TOKEN`

## Supported actions

- Get a Jira issue by key.
- Execute JQL search.

## Local command helpers

- `python3 scripts/fetch-jira.py issue ENG-1234`
- `python3 scripts/fetch-jira.py jql "project = ENG ORDER BY updated DESC"`
- `python3 scripts/data-router.py jira ENG-1234`
- `python3 scripts/data-router.py jql "project = ENG ORDER BY updated DESC"`
- `python3 mcp/bridge-router.py jira_issue ENG-1234`
- `python3 mcp/bridge-router.py jira_jql "project = ENG ORDER BY updated DESC"`

## Notes

- `HTTP 404` with `Issue Does Not Exist` usually means auth succeeded but the key is invalid or inaccessible.
- This skill does not depend on Confluence permissions.
