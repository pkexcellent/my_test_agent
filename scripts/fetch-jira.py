#!/usr/bin/env python3
import base64
import os
import sys
import urllib.parse
from pathlib import Path

from common import emit_text, load_env, request_json


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/fetch-jira.py issue <ISSUE_KEY>", file=sys.stderr)
    print("  python3 scripts/fetch-jira.py jql <JQL_QUERY>", file=sys.stderr)


def build_auth_header(project_root: Path) -> str:
    global_auth_mode = os.getenv("ATLASSIAN_AUTH_MODE", "basic")
    jira_auth_mode = os.getenv("ATLASSIAN_JIRA_AUTH_MODE", global_auth_mode)
    default_email = os.getenv("ATLASSIAN_EMAIL", "")
    default_token = os.getenv("ATLASSIAN_API_TOKEN", "")
    jira_email = os.getenv("ATLASSIAN_JIRA_EMAIL", default_email)
    jira_token = os.getenv("ATLASSIAN_JIRA_API_TOKEN", default_token)

    if jira_auth_mode == "basic":
        if not jira_email or not jira_token:
            print(
                "For basic Jira auth, ATLASSIAN_JIRA_EMAIL/ATLASSIAN_JIRA_API_TOKEN "
                "(or global ATLASSIAN_EMAIL/ATLASSIAN_API_TOKEN) are required.",
                file=sys.stderr,
            )
            print(f"Set them in your shell or add them to {project_root}/.env", file=sys.stderr)
            sys.exit(1)
        token = base64.b64encode(f"{jira_email}:{jira_token}".encode("utf-8")).decode("utf-8")
        return f"Basic {token}"

    if jira_auth_mode == "bearer":
        if not jira_token:
            print(
                "For bearer Jira auth, ATLASSIAN_JIRA_API_TOKEN (or ATLASSIAN_API_TOKEN) is required.",
                file=sys.stderr,
            )
            print(f"Set it in your shell or add it to {project_root}/.env", file=sys.stderr)
            sys.exit(1)
        return f"Bearer {jira_token}"

    print(f"Unsupported Jira auth mode: {jira_auth_mode}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    load_env(project_root)

    if len(sys.argv) < 3:
        usage()
        sys.exit(1)

    mode = sys.argv[1]
    query = " ".join(sys.argv[2:])
    jira_base = os.getenv("ATLASSIAN_JIRA_BASE_URL", "https://jira.freewheel.tv").rstrip("/")
    jira_api_version = os.getenv("JIRA_API_VERSION", "2")
    auth_header = build_auth_header(project_root)
    headers = [f"Authorization: {auth_header}", "Accept: application/json"]

    if mode == "issue":
        url = f"{jira_base}/rest/api/{jira_api_version}/issue/{query}"
        emit_text(request_json(url, headers, "Jira", retry_56=2))
        return

    if mode == "jql":
        params = urllib.parse.urlencode({"jql": query, "maxResults": "20"})
        url = f"{jira_base}/rest/api/{jira_api_version}/search?{params}"
        emit_text(request_json(url, headers, "Jira", retry_56=2))
        return

    usage()
    sys.exit(1)


if __name__ == "__main__":
    main()
