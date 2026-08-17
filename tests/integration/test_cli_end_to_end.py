from pathlib import Path

from docs_sync.cli import run
from docs_sync.models import NOT_FOUND
from tests.conftest import fixture_path


def test_cli_writes_documentation_for_happy_repo(tmp_path):
    output = tmp_path / "DOCUMENTATION.md"
    code = run(["--path", str(fixture_path("happy_repo")), "--output", str(output)])
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert "# Repository Documentation" in text
    assert "demo-service" in text
    assert "GET /health" in text
    assert "DEMO_API_TOKEN" in text
    assert "ghp_" not in text


def test_cli_marks_missing_fields_not_found(tmp_path):
    output = tmp_path / "DOCUMENTATION.md"
    code = run(["--path", str(fixture_path("missing_fields_repo")), "--output", str(output)])
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert f"## License\n{NOT_FOUND}" in text
    assert f"## README Summary\n{NOT_FOUND}" in text
    assert f"## API Endpoints\n{NOT_FOUND}" in text


def test_cli_handles_empty_repo(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    output = tmp_path / "DOCUMENTATION.md"
    code = run(["--path", str(empty), "--output", str(output)])
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert NOT_FOUND in text
    assert "Repository is empty" in text


def test_cli_rejects_missing_path(tmp_path):
    code = run(["--path", str(tmp_path / "nope"), "--output", str(tmp_path / "out.md")])
    assert code == 2


def test_cli_check_only_does_not_write_file(tmp_path):
    output = tmp_path / "DOCUMENTATION.md"
    code = run(
        [
            "--path",
            str(fixture_path("happy_repo")),
            "--output",
            str(output),
            "--check-only",
        ]
    )
    assert code == 0
    assert not output.exists()


def test_cli_never_copies_secret_file_values(tmp_path):
    repo = tmp_path / "secret_repo"
    repo.mkdir()
    (repo / "README.md").write_text("# Secret Fixture\n", encoding="utf-8")
    (repo / ".env").write_text(
        "GITHUB_TOKEN=ghp_thisShouldNeverAppearInOutput1234567890\nPASSWORD=super-secret\n",
        encoding="utf-8",
    )
    output = tmp_path / "DOCUMENTATION.md"
    code = run(["--path", str(repo), "--output", str(output)])
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert "ghp_" not in text
    assert "super-secret" not in text
    assert "PASSWORD=" not in text


def test_cli_github_failure_still_writes_local_doc(tmp_path, monkeypatch):
    from urllib.error import URLError

    def fake_urlopen(request, timeout=10):
        raise URLError("network down")

    monkeypatch.setattr("docs_sync.github_client.urllib.request.urlopen", fake_urlopen)
    output = tmp_path / "DOCUMENTATION.md"
    code = run(
        [
            "--path",
            str(fixture_path("happy_repo")),
            "--github",
            "acme/demo-service",
            "--output",
            str(output),
        ]
    )
    assert code == 0
    text = output.read_text(encoding="utf-8")
    assert "demo-service" in text
    assert f"## GitHub\n{NOT_FOUND}" in text
    assert "GitHub API request failed" in text
