# Skill: Private GitHub Reader

## Purpose

Read code, pull requests, and metadata from private GitHub repositories.

## Access mode

- Preferred: MCP server for GitHub if your environment provides one.
- Active fallback: direct GitHub REST API calls with a personal access token.

## Required environment variables

- `GITHUB_HOST` (current: `github.freewheel.tv`)
- Optional `GITHUB_API_BASE` (override exact API URL, for example `https://github.freewheel.tv/api/v3`)
- `GITHUB_TOKEN`
- Optional `GITHUB_ORG`

## Supported actions

- Read repository metadata.
- List pull requests.
- Read file contents from a branch/ref.

## Local command helpers

- `python3 scripts/fetch-github.py repo owner repo-name`
- `python3 scripts/fetch-github.py prs owner repo-name`
- `python3 scripts/fetch-github.py file owner repo-name path/to/file main`
- `python3 scripts/data-router.py github-file owner repo-name path/to/file main /path/to/local/repo`
- `python3 mcp/bridge-router.py github_prs owner repo-name /path/to/local/repo`

## Notes

- Token should include read-only repo scope for least privilege.
- If direct API is blocked, use the local git fallback skill.
