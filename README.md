# My Agent Toolkit

A collaboration-friendly toolkit for building and running MCP-enabled Copilot agent workflows.

## Project goals

- Reusable prompt workflows (`prompts/`)
- Durable domain knowledge (`knowledge/`)
- Stable MCP tool interfaces (`mcp/`)
- Lightweight data access backends (`scripts/`)

## Directory layout

- `prompts/`: workflow prompts for agent tasks
- `knowledge/`: reusable facts, hypotheses, and playbooks
- `skills/`: skill definitions and usage policies
- `scripts/`: Python CLIs for wiki/jira/github/local-git reads
- `mcp/`: MCP bridge router and server config examples
- `docs/`: architecture and workflow references

## Quick start

1. Configure `.env` from `.env.example`.
2. Validate scaffold:
   - `python3 scripts/validate.py`
3. Test core tools:
   - `python3 mcp/bridge-router.py wiki_search "FITS"`
   - `python3 mcp/bridge-router.py jira_jql "project = AIM ORDER BY updated DESC"`

## Collaboration workflow

1. Add or improve knowledge in `knowledge/`.
2. Keep prompts focused on process, not large static facts.
3. Reuse shared helpers in `scripts/common.py` for new scripts.
4. Document behavior changes in `docs/` and prompt/knowledge files.

## Key docs

- `CONTRIBUTING.md`
- `docs/ARCHITECTURE.md`
- `knowledge/index.md`
- `prompts/README.md`
