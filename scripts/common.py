#!/usr/bin/env python3
import os
import subprocess
import sys
import time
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


def request_json(url: str, headers: list[str], service_name: str, retry_56: int = 0) -> str:
    cmd = ["curl", "-sS"]
    for header in headers:
        cmd.extend(["-H", header])
    cmd.extend(["-w", "\n__HTTP_STATUS__:%{http_code}", url])

    attempts = max(1, retry_56 + 1)
    last_result: subprocess.CompletedProcess[str] | None = None

    for attempt in range(1, attempts + 1):
        result = subprocess.run(cmd, capture_output=True, text=True)
        last_result = result
        if result.returncode == 0:
            break
        if result.returncode == 56 and attempt < attempts:
            # Some upstreams may reset connection sporadically.
            time.sleep(0.4 * attempt)
            continue

        print(f"Request failed at network/transport level (curl exit {result.returncode}).", file=sys.stderr)
        if result.stdout.strip():
            print("Response body:", file=sys.stderr)
            print(result.stdout, file=sys.stderr)
        if result.stderr.strip():
            print(result.stderr, file=sys.stderr)
        sys.exit(56)

    assert last_result is not None
    marker = "\n__HTTP_STATUS__:"
    body, sep, status_text = last_result.stdout.rpartition(marker)
    if not sep:
        print("Unexpected response format from curl.", file=sys.stderr)
        sys.exit(56)

    status_code = int(status_text.strip())
    if status_code >= 400:
        print(f"HTTP {status_code} from {service_name} endpoint.", file=sys.stderr)
        if body.strip():
            print("Response body:", file=sys.stderr)
            print(body, file=sys.stderr)
        sys.exit(22)

    return body


def emit_text(payload: str) -> None:
    try:
        print(payload)
    except BrokenPipeError:
        sys.exit(0)
