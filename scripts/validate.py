#!/usr/bin/env python3
import os
import sys


def main() -> None:
    required_paths = [
        "README.md",
        "CONTRIBUTING.md",
        "docs/ARCHITECTURE.md",
        "package.json",
        "src/index.mjs",
        "src/manifest.json",
        "prompts",
        "prompts/issue-analysis.prompt.md",
        "prompts/wiki-driven-code-change.prompt.md",
        "knowledge",
        "knowledge/index.md",
        "knowledge/issue-analysis/knowledge.md",
        "skills",
        "mcp",
        "scripts/common.py",
        "scripts/fetch-wiki.py",
        "scripts/fetch-jira.py",
        "scripts/fetch-atlassian.py",
        "scripts/fetch-github.py",
        "scripts/data-router.py",
        "scripts/read-local-git.py",
        "mcp/bridge-router.py",
        "skills/wiki-read.skill.md",
        "skills/jira-read.skill.md",
        "skills/github-private-read.skill.md",
        "skills/local-git-read.skill.md",
        ".env.example",
        ".github/copilot-instructions.md",
    ]
    missing = [path for path in required_paths if not os.path.exists(path)]
    if missing:
        print(f"Missing required scaffold items: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)
    print("Workspace scaffold looks complete.")


if __name__ == "__main__":
    main()
