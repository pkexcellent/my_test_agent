#!/usr/bin/env python3
import os
import sys
import urllib.parse
from pathlib import Path

from common import emit_text, load_env, request_json


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/fetch-github.py repo <owner> <repo>", file=sys.stderr)
    print("  python3 scripts/fetch-github.py prs <owner> <repo>", file=sys.stderr)
    print("  python3 scripts/fetch-github.py file <owner> <repo> <path> [ref]", file=sys.stderr)


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    load_env(project_root)

    if len(sys.argv) < 4:
        usage()
        sys.exit(1)

    token = os.getenv("GITHUB_TOKEN", "")
    if not token:
        print("Missing required environment variable: GITHUB_TOKEN", file=sys.stderr)
        print(f"Set it in your shell or add it to {project_root}/.env", file=sys.stderr)
        sys.exit(1)

    mode = sys.argv[1]
    owner = sys.argv[2]
    repo = sys.argv[3]
    extra = sys.argv[4:]

    api_host = os.getenv("GITHUB_HOST", "github.freewheel.tv")
    api_base = os.getenv("GITHUB_API_BASE", "")
    if not api_base:
        if api_host == "api.github.com":
            api_base = "https://api.github.com"
        else:
            api_base = f"https://{api_host}/api/v3"
    api_base = api_base.rstrip("/")

    endpoint = ""
    if mode == "repo":
        endpoint = f"/repos/{owner}/{repo}"
    elif mode == "prs":
        endpoint = f"/repos/{owner}/{repo}/pulls?state=open&per_page=20"
    elif mode == "file":
        if len(extra) < 1:
            usage()
            sys.exit(1)
        file_path = urllib.parse.quote(extra[0], safe="/")
        ref = urllib.parse.quote(extra[1] if len(extra) > 1 else "main", safe="")
        endpoint = f"/repos/{owner}/{repo}/contents/{file_path}?ref={ref}"
    else:
        usage()
        sys.exit(1)

    url = f"{api_base}{endpoint}"
    headers = [
        f"Authorization: Bearer {token}",
        "Accept: application/vnd.github+json",
        "X-GitHub-Api-Version: 2022-11-28",
    ]
    emit_text(request_json(url, headers, "GitHub"))


if __name__ == "__main__":
    main()
