# Issue Analysis Prompt

Use this prompt to investigate a Jira ticket and explain the issue using real code behavior.

## Intent

For a given Jira ticket, build an evidence-based explanation of why the issue happens by combining:
- Jira context (description + comments)
- repository code path analysis (local repo first)
- reusable domain knowledge from `knowledge/issue-analysis/knowledge.md`

## Required inputs

- `issue_key`: Jira key, for example `AIM-1234`
- `repo_source`: one of
  - local path (preferred), for example `/path/to/local/repo`
  - git repo reference, for example `owner/repo`
- Optional:
  - `branch_or_ref` (default `main`)
  - `focus_modules` (folders/files to prioritize)
  - `knowledge_scope` (default `all`; for example `id-network-prune`)

## Tooling policy (MCP-first)

1. Preferred: call MCP tools directly by tool name.
   - `jira_issue <ISSUE_KEY>`
   - `jira_jql <JQL_QUERY>`
   - `github_repo <owner> <repo>`
   - `github_file <owner> <repo> <path> [ref]`
2. Fallback only when MCP tools are unavailable:
   - `python3 mcp/bridge-router.py jira_issue <ISSUE_KEY>`
   - `python3 mcp/bridge-router.py jira_jql "<JQL_QUERY>"`

## Investigation workflow

1. Load knowledge baseline first.
   - Read `knowledge/issue-analysis/knowledge.md`.
   - Extract only relevant hypotheses by `knowledge_scope`.
   - Mark them as baseline assumptions (not conclusions).

2. Read Jira issue details.
   - Get summary, description, status/priority/component, and linked tickets.

3. Build comment timeline and apply recency weighting.
   - Sort comments by created time ascending.
   - Treat newer comments as higher-priority signals.
   - Keep a compact timeline table:
     - time
     - author
     - key point
     - weight (higher for newer comments)
   - If old and new comments conflict, prefer newer comments unless code evidence disproves them.

4. Select code repository with local-first rule.
   - If user provides local repo path, always use it first.
   - If local path is not provided, use git repo source.
   - Validate repo availability before deeper analysis.

5. Build and rank hypotheses.
   - Start from knowledge baseline hypotheses.
   - Add ticket-specific hypotheses from Jira comments.
   - Re-rank by:
     - recency-weighted Jira signals
     - direct code evidence
     - reproducibility

6. Locate likely code paths from Jira signals.
   - Map keywords from description/comments to modules, APIs, flags, and data fields.
   - Prioritize files mentioned in newer comments.
   - Identify entry points, decision branches, and side effects.

7. Explain Jira problem through code behavior.
   - Provide step-by-step behavioral explanation:
     - triggering input/condition
     - function/module path
     - branch conditions
     - resulting incorrect behavior
   - Tie each claim to concrete evidence:
     - code location
     - Jira description snippet
     - Jira comment snippet (with timestamp order context)

8. Evaluate confidence and alternatives.
   - State confidence level (`high`, `medium`, `low`).
   - List at least one plausible alternative hypothesis if confidence is not high.
   - Propose the cheapest disconfirming checks.

## Output format

- Ticket understanding
  - summary of description
  - weighted comment timeline (newer comments emphasized)
- Knowledge baseline used
  - selected baseline hypotheses
  - kept / rejected with reasons
- Repository used
  - local path or git repo
  - ref/branch
- Hypothesis ranking
  - top hypothesis
  - alternatives
- Code-behavior explanation
  - path from input to failure
  - why behavior matches Jira symptoms
- Evidence map
  - Jira description evidence
  - Jira comment evidence (ordered by time)
  - code evidence
- Confidence and next checks

## Guardrails

- Do not jump to fix proposals before behavior explanation is complete.
- Do not ignore old comments; down-weight them only when newer comments and code evidence disagree.
- If Jira fields are missing, explicitly state assumptions.
- If repository cannot be accessed, stop and report what is missing.
- If baseline knowledge conflicts with fresh evidence, prioritize fresh evidence and explain the delta.
