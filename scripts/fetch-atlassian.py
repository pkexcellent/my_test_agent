#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/fetch-atlassian.py wiki <query>", file=sys.stderr)
    print("  python3 scripts/fetch-atlassian.py jira <ISSUE_KEY>", file=sys.stderr)
    print("  python3 scripts/fetch-atlassian.py jql <JQL_QUERY>", file=sys.stderr)


def main() -> None:
    if len(sys.argv) < 3:
        usage()
        sys.exit(1)

    mode = sys.argv[1]
    args = sys.argv[2:]
    script_dir = Path(__file__).resolve().parent
    py = sys.executable

    if mode == "wiki":
        cmd = [py, str(script_dir / "fetch-wiki.py"), *args]
    elif mode == "jira":
        cmd = [py, str(script_dir / "fetch-jira.py"), "issue", *args]
    elif mode == "jql":
        cmd = [py, str(script_dir / "fetch-jira.py"), "jql", *args]
    else:
        usage()
        sys.exit(1)

    result = subprocess.run(cmd)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
