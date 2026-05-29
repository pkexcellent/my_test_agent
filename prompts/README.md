# Prompts

Prompt files define agent workflows and decision policies.

## Conventions

- Keep prompts workflow-focused.
- Do not store large domain facts directly in prompts.
- Reference knowledge files under `knowledge/` for reusable facts.
- Use MCP-first tool naming in workflow steps.

## Current prompts

- `issue-analysis.prompt.md`
- `wiki-driven-code-change.prompt.md`
- `wiki-check.prompt.md`
- `daily-code-review.prompt.md`
