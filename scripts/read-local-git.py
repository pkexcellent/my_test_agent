#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/read-local-git.py commits <repo-path> [limit]", file=sys.stderr)
    print("  python3 scripts/read-local-git.py show <repo-path> <commit-sha>", file=sys.stderr)
    print("  python3 scripts/read-local-git.py file <repo-path> <ref> <path>", file=sys.stderr)


def run_git(repo_path: Path, args: list[str]) -> int:
    result = subprocess.run(["git", "-C", str(repo_path), *args], text=True, capture_output=True)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result.returncode


def main() -> None:
    if len(sys.argv) < 3:
        usage()
        sys.exit(1)

    mode = sys.argv[1]
    repo_path = Path(sys.argv[2]).expanduser().resolve()
    args = sys.argv[3:]

    if not (repo_path / ".git").exists():
        print(f"Not a git repository: {repo_path}", file=sys.stderr)
        sys.exit(1)

    if mode == "commits":
        limit = args[0] if args else "20"
        code = run_git(repo_path, ["log", "--oneline", "-n", limit])
        sys.exit(code)

    if mode == "show":
        if len(args) != 1:
            usage()
            sys.exit(1)
        code = run_git(repo_path, ["show", args[0]])
        sys.exit(code)

    if mode == "file":
        if len(args) != 2:
            usage()
            sys.exit(1)
        ref, file_path = args
        code = run_git(repo_path, ["show", f"{ref}:{file_path}"])
        sys.exit(code)

    usage()
    sys.exit(1)


if __name__ == "__main__":
    main()
