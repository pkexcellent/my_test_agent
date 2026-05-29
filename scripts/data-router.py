#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path


def load_env(project_root: Path) -> None:
    env_path = project_root / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if key and key not in os.environ:
            os.environ[key] = value


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/data-router.py wiki <query>", file=sys.stderr)
    print("  python3 scripts/data-router.py jira <ISSUE_KEY>", file=sys.stderr)
    print("  python3 scripts/data-router.py jql <JQL_QUERY>", file=sys.stderr)
    print("  python3 scripts/data-router.py github-repo <owner> <repo> [local-repo-path]", file=sys.stderr)
    print("  python3 scripts/data-router.py github-prs <owner> <repo> [local-repo-path]", file=sys.stderr)
    print("  python3 scripts/data-router.py github-file <owner> <repo> <file-path> [ref] [local-repo-path]", file=sys.stderr)


def run_and_stream(cmd: list[str]) -> int:
    process = subprocess.run(cmd, text=True, capture_output=True)
    if process.stdout:
        try:
            print(process.stdout, end="")
        except BrokenPipeError:
            return 0
    if process.stderr:
        try:
            print(process.stderr, end="", file=sys.stderr)
        except BrokenPipeError:
            return 0
    return process.returncode


def resolve_local_repo(candidate: str | None) -> str:
    if candidate:
        return candidate
    return os.getenv("LOCAL_GIT_FALLBACK_REPO", "")


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    load_env(project_root)

    if len(sys.argv) < 3:
        usage()
        sys.exit(1)

    mode = sys.argv[1]
    args = sys.argv[2:]
    py = sys.executable

    if mode == "wiki":
        sys.exit(run_and_stream([py, str(script_dir / "fetch-wiki.py"), *args]))
    if mode == "jira":
        sys.exit(run_and_stream([py, str(script_dir / "fetch-jira.py"), "issue", *args]))
    if mode == "jql":
        sys.exit(run_and_stream([py, str(script_dir / "fetch-jira.py"), "jql", *args]))

    if mode == "github-repo":
        if len(args) < 2:
            usage()
            sys.exit(1)
        owner, repo = args[0], args[1]
        local_repo = resolve_local_repo(args[2] if len(args) > 2 else None)
        code = run_and_stream([py, str(script_dir / "fetch-github.py"), "repo", owner, repo])
        if code == 0:
            sys.exit(0)
        if not local_repo:
            print("Remote GitHub read failed and no local fallback repo was provided.", file=sys.stderr)
            print("Set LOCAL_GIT_FALLBACK_REPO or pass a local repo path as the last argument.", file=sys.stderr)
            sys.exit(1)
        print(f'{{"fallback":"local-git","mode":"repo","repo":"{owner}/{repo}"}}')
        sys.exit(run_and_stream([py, str(script_dir / "read-local-git.py"), "commits", local_repo, "1"]))

    if mode == "github-prs":
        if len(args) < 2:
            usage()
            sys.exit(1)
        owner, repo = args[0], args[1]
        local_repo = resolve_local_repo(args[2] if len(args) > 2 else None)
        code = run_and_stream([py, str(script_dir / "fetch-github.py"), "prs", owner, repo])
        if code == 0:
            sys.exit(0)
        if not local_repo:
            print("Remote GitHub read failed and no local fallback repo was provided.", file=sys.stderr)
            print("Set LOCAL_GIT_FALLBACK_REPO or pass a local repo path as the last argument.", file=sys.stderr)
            sys.exit(1)
        print(
            f'{{"fallback":"local-git","mode":"prs","repo":"{owner}/{repo}",'
            '"note":"showing latest local commits as fallback"}}'
        )
        sys.exit(run_and_stream([py, str(script_dir / "read-local-git.py"), "commits", local_repo, "20"]))

    if mode == "github-file":
        if len(args) < 3:
            usage()
            sys.exit(1)
        owner, repo, file_path = args[0], args[1], args[2]
        ref = args[3] if len(args) > 3 else "main"
        local_repo = resolve_local_repo(args[4] if len(args) > 4 else None)
        code = run_and_stream([py, str(script_dir / "fetch-github.py"), "file", owner, repo, file_path, ref])
        if code == 0:
            sys.exit(0)
        if not local_repo:
            print("Remote GitHub read failed and no local fallback repo was provided.", file=sys.stderr)
            print("Set LOCAL_GIT_FALLBACK_REPO or pass a local repo path as the last argument.", file=sys.stderr)
            sys.exit(1)
        print(
            f'{{"fallback":"local-git","mode":"file","repo":"{owner}/{repo}",'
            f'"ref":"{ref}","path":"{file_path}"}}'
        )
        sys.exit(run_and_stream([py, str(script_dir / "read-local-git.py"), "file", local_repo, ref, file_path]))

    usage()
    sys.exit(1)


if __name__ == "__main__":
    main()
