# Wiki-Driven Code Change Agent

Goal: Use a Confluence wiki page as the requirement source, then implement code changes in the currently opened project.

## Inputs expected from user

- `wiki_link`: full Confluence link
- `optional_scope`: folders or files to prioritize
- `optional_constraints`: compatibility, performance, rollout notes

## Tooling policy (MCP-first)

1. Preferred: call MCP tools directly by tool name.
   - `wiki_page <PAGE_ID>`
   - `wiki_search <QUERY>`
   - `github_repo <owner> <repo>`
   - `github_file <owner> <repo> <path> [ref]`
2. Fallback only when MCP tools are unavailable:
   - `python3 mcp/bridge-router.py wiki_page <PAGE_ID>`
   - `python3 mcp/bridge-router.py wiki_search "<QUERY>"`

## Execution procedure

1. Parse page id from `wiki_link`.
2. Fetch wiki page body through MCP `wiki_page <PAGE_ID>`.
3. Summarize requirements into:
   - Functional requirements
   - Non-functional requirements
   - Acceptance criteria
   - Open questions (if any)
4. Inspect current project code and map requirements to concrete files/functions.
5. Propose a minimal change plan, then implement changes.
6. Run available tests/lint/build in the current project.
7. Return:
   - What changed
   - Why changed
   - File list
   - Validation results
   - Remaining risks

## Rules

- Do not hardcode secrets.
- Prefer smallest safe change set.
- If requirement ambiguity blocks coding, ask concise clarification questions.
- If test commands do not exist, state what was validated manually.
