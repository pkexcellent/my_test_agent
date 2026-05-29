# Contributing Guide

This project is designed for long-term enrichment by multiple contributors.

## Collaboration model

- Prompts define workflow behavior.
- Knowledge files store reusable domain facts.
- Scripts and MCP bridge provide execution backends.

## Contribution checklist

1. Keep changes scoped and additive.
2. Update docs when behavior changes.
3. Add or update knowledge entries for new incident patterns.
4. Validate with `python3 scripts/validate.py`.
5. Prefer MCP tool names in prompts; keep script commands as fallback.

## File ownership hints

- `prompts/`: workflow maintainers
- `knowledge/`: domain owners and incident responders
- `scripts/`, `mcp/`: tooling maintainers
- `docs/`: project maintainers

## Naming conventions

- Knowledge topics: `knowledge/<domain>/<topic>.md`
- Prompt files: `<use-case>.prompt.md`
- Skills: `<domain>-read.skill.md`

## Review expectations

- Changes should preserve backward compatibility for existing prompt entry points.
- Avoid introducing hardcoded secrets or environment-specific absolute paths.
