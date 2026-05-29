# Scripts

Python command-line tools used by prompts, MCP bridge, and tasks.

## Design goals

- Keep scripts small and composable.
- Reuse shared helpers from `scripts/common.py`.
- Return machine-readable JSON on success.
- Emit actionable errors on failure.

## Core scripts

- `fetch-wiki.py`: Confluence search/page reader
- `fetch-jira.py`: Jira issue/JQL reader
- `fetch-github.py`: GitHub repo/pr/file reader
- `data-router.py`: remote-first router with fallback
- `read-local-git.py`: local git fallback reader
- `validate.py`: scaffold integrity checker
