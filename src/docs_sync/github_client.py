from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any

from docs_sync.models import NOT_FOUND, DocSnapshot

GITHUB_API = "https://api.github.com/repos/{slug}"
REQUEST_TIMEOUT_SECONDS = 10


def _headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "automated-docs-sync",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_github_metadata(slug: str, snapshot: DocSnapshot) -> DocSnapshot:
    url = GITHUB_API.format(slug=slug)
    request = urllib.request.Request(url, headers=_headers(), method="GET")
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            payload: dict[str, Any] = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            snapshot.warnings.append(f"GitHub repository not found: {slug}")
        else:
            snapshot.warnings.append(f"GitHub API failed with HTTP {exc.code}.")
        snapshot.github_url = NOT_FOUND
        return snapshot
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        snapshot.warnings.append("GitHub API request failed. Remote fields marked Not Found.")
        snapshot.github_url = NOT_FOUND
        return snapshot

    html_url = str(payload.get("html_url") or "").strip()
    snapshot.github_url = html_url or NOT_FOUND

    remote_description = str(payload.get("description") or "").strip()
    if snapshot.description == NOT_FOUND and remote_description:
        snapshot.description = remote_description

    remote_license = payload.get("license")
    if snapshot.license_name == NOT_FOUND and isinstance(remote_license, dict):
        snapshot.license_name = str(remote_license.get("spdx_id") or NOT_FOUND)

    return snapshot
