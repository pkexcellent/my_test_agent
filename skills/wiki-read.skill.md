# Skill: Confluence Wiki Reader

## Purpose

Fetch Confluence wiki content independently of Jira.

## Access mode

- Preferred: MCP route via `wiki_search` in bridge router.
- Direct: Confluence REST API via dedicated script.

## Required environment variables

- `ATLASSIAN_WIKI_BASE_URL` (current: `https://freewheel.atlassian.net/wiki`)
- `ATLASSIAN_WIKI_AUTH_MODE` (`basic` or `bearer`, optional)
- `ATLASSIAN_WIKI_EMAIL` (required for `basic`, optional override)
- `ATLASSIAN_WIKI_API_TOKEN` (optional override)

Fallback to global auth vars if service-specific vars are not set:

- `ATLASSIAN_AUTH_MODE`
- `ATLASSIAN_EMAIL`
- `ATLASSIAN_API_TOKEN`

## Supported actions

- Search Confluence content by query text.

## Local command helpers

- `python3 scripts/fetch-wiki.py "query text"`
- `python3 scripts/data-router.py wiki "query text"`
- `python3 mcp/bridge-router.py wiki_search "query text"`
- `python3 mcp/bridge-router.py wiki_direct "query text"`

## Notes

- This skill does not depend on Jira credentials.