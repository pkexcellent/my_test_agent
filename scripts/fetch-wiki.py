#!/usr/bin/env python3
import base64
import os
import sys
import urllib.parse
from pathlib import Path

from common import emit_text, load_env, request_json


def usage() -> None:
    print("Usage:", file=sys.stderr)
    print("  python3 scripts/fetch-wiki.py <query>", file=sys.stderr)
    print("  python3 scripts/fetch-wiki.py search <query>", file=sys.stderr)
    print("  python3 scripts/fetch-wiki.py page <content-id>", file=sys.stderr)


def build_auth_header(project_root: Path) -> str:
    global_auth_mode = os.getenv("ATLASSIAN_AUTH_MODE", "basic")
    wiki_auth_mode = os.getenv("ATLASSIAN_WIKI_AUTH_MODE", global_auth_mode)
    default_email = os.getenv("ATLASSIAN_EMAIL", "")
    default_token = os.getenv("ATLASSIAN_API_TOKEN", "")
    wiki_email = os.getenv("ATLASSIAN_WIKI_EMAIL", default_email)
    wiki_token = os.getenv("ATLASSIAN_WIKI_API_TOKEN", default_token)

    if wiki_auth_mode == "basic":
        if not wiki_email or not wiki_token:
            print(
                "For basic wiki auth, ATLASSIAN_WIKI_EMAIL/ATLASSIAN_WIKI_API_TOKEN "
                "(or global ATLASSIAN_EMAIL/ATLASSIAN_API_TOKEN) are required.",
                file=sys.stderr,
            )
            print(f"Set them in your shell or add them to {project_root}/.env", file=sys.stderr)
            sys.exit(1)
        token = base64.b64encode(f"{wiki_email}:{wiki_token}".encode("utf-8")).decode("utf-8")
        return f"Basic {token}"

    if wiki_auth_mode == "bearer":
        if not wiki_token:
            print(
                "For bearer wiki auth, ATLASSIAN_WIKI_API_TOKEN (or ATLASSIAN_API_TOKEN) is required.",
                file=sys.stderr,
            )
            print(f"Set it in your shell or add it to {project_root}/.env", file=sys.stderr)
            sys.exit(1)
        return f"Bearer {wiki_token}"

    print(f"Unsupported wiki auth mode: {wiki_auth_mode}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    load_env(project_root)

    if len(sys.argv) < 2:
        usage()
        sys.exit(1)

    mode = "search"
    args = sys.argv[1:]
    if args[0] in {"search", "page"}:
        mode = args[0]
        args = args[1:]
        if not args:
            usage()
            sys.exit(1)

    query = " ".join(args)
    wiki_base = os.getenv("ATLASSIAN_WIKI_BASE_URL", "https://freewheel.atlassian.net/wiki").rstrip("/")
    auth_header = build_auth_header(project_root)

    if mode == "page":
        url = f"{wiki_base}/rest/api/content/{query}?expand=body.storage,version,space"
        emit_text(request_json(url, [f"Authorization: {auth_header}", "Accept: application/json"], "Confluence"))
        return

    params = urllib.parse.urlencode({"cql": f'text~"{query}"', "limit": "10"})
    url = f"{wiki_base}/rest/api/content/search?{params}"
    emit_text(request_json(url, [f"Authorization: {auth_header}", "Accept: application/json"], "Confluence"))


if __name__ == "__main__":
    main()
