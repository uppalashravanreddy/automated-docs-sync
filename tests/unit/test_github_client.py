import json
from io import BytesIO
from urllib.error import HTTPError, URLError

from docs_sync.github_client import fetch_github_metadata
from docs_sync.models import NOT_FOUND, DocSnapshot


class _Response:
    def __init__(self, payload: dict):
        self._payload = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def test_github_not_found_marks_field(monkeypatch):
    def fake_urlopen(request, timeout=10):
        raise HTTPError(request.full_url, 404, "Not Found", hdrs=None, fp=BytesIO())

    monkeypatch.setattr("docs_sync.github_client.urllib.request.urlopen", fake_urlopen)
    snapshot = fetch_github_metadata("acme/missing", DocSnapshot())
    assert snapshot.github_url == NOT_FOUND
    assert any("not found" in warning.lower() for warning in snapshot.warnings)


def test_github_network_failure_is_graceful(monkeypatch):
    def fake_urlopen(request, timeout=10):
        raise URLError("timed out")

    monkeypatch.setattr("docs_sync.github_client.urllib.request.urlopen", fake_urlopen)
    snapshot = fetch_github_metadata("acme/demo", DocSnapshot())
    assert snapshot.github_url == NOT_FOUND
    assert snapshot.warnings


def test_github_success_fills_missing_fields(monkeypatch):
    def fake_urlopen(request, timeout=10):
        return _Response(
            {
                "html_url": "https://github.com/acme/demo",
                "description": "Remote description",
                "license": {"spdx_id": "Apache-2.0"},
            }
        )

    monkeypatch.setattr("docs_sync.github_client.urllib.request.urlopen", fake_urlopen)
    snapshot = fetch_github_metadata("acme/demo", DocSnapshot())
    assert snapshot.github_url == "https://github.com/acme/demo"
    assert snapshot.description == "Remote description"
    assert snapshot.license_name == "Apache-2.0"
