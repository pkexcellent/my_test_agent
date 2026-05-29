#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 mcp/bridge-router.py <tool-name> [args...]", file=sys.stderr)
    print("Tool names:", file=sys.stderr)
    print("  wiki_search <query>", file=sys.stderr)
    print("  wiki_direct <query>", file=sys.stderr)
    print("  jira_issue <issue-key>", file=sys.stderr)
    print("  jira_jql <jql-query>", file=sys.stderr)
    print("  jira_direct_issue <issue-key>", file=sys.stderr)
    print("  jira_direct_jql <jql-query>", file=sys.stderr)
    print("  github_repo <owner> <repo> [local-repo-path]", file=sys.stderr)
    print("  github_prs <owner> <repo> [local-repo-path]", file=sys.stderr)
    print("  github_file <owner> <repo> <file-path> [ref] [local-repo-path]", file=sys.stderr)


def run_cmd(cmd: list[str]) -> int:
    result = subprocess.run(cmd)
    return result.returncode


def main() -> None:
    if len(sys.argv) < 3:
        usage()
        sys.exit(1)

    tool_name = sys.argv[1]
    args = sys.argv[2:]

    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    py = sys.executable

    router_script = project_root / "scripts" / "data-router.py"
    wiki_script = project_root / "scripts" / "fetch-wiki.py"
    jira_script = project_root / "scripts" / "fetch-jira.py"

    if tool_name == "wiki_search":
        sys.exit(run_cmd([py, str(router_script), "wiki", *args]))
    if tool_name == "wiki_direct":
        sys.exit(run_cmd([py, str(wiki_script), *args]))
    if tool_name == "jira_issue":
        sys.exit(run_cmd([py, str(router_script), "jira", *args]))
    if tool_name == "jira_jql":
        sys.exit(run_cmd([py, str(router_script), "jql", *args]))
    if tool_name == "jira_direct_issue":
        sys.exit(run_cmd([py, str(jira_script), "issue", *args]))
    if tool_name == "jira_direct_jql":
        sys.exit(run_cmd([py, str(jira_script), "jql", *args]))
    if tool_name == "github_repo":
        sys.exit(run_cmd([py, str(router_script), "github-repo", *args]))
    if tool_name == "github_prs":
        sys.exit(run_cmd([py, str(router_script), "github-prs", *args]))
    if tool_name == "github_file":
        sys.exit(run_cmd([py, str(router_script), "github-file", *args]))

    usage()
    sys.exit(1)


if __name__ == "__main__":
    main()
