from docs_sync.models import NOT_FOUND
from docs_sync.scanner import is_empty_repository, scan_repository
from tests.conftest import fixture_path


def test_scan_happy_repo_extracts_known_fields():
    snapshot = scan_repository(fixture_path("happy_repo"))
    assert snapshot.project_name == "demo-service"
    assert "JavaScript" in snapshot.languages
    assert "express" in snapshot.dependencies
    assert snapshot.license_name == "MIT"
    assert "GET /health" in snapshot.api_endpoints
    assert "DEMO_API_TOKEN" in snapshot.env_var_names
    assert "start" in snapshot.scripts
    assert snapshot.readme_summary != NOT_FOUND


def test_scan_missing_fields_uses_not_found():
    snapshot = scan_repository(fixture_path("missing_fields_repo"))
    assert snapshot.description == NOT_FOUND
    assert snapshot.license_name == NOT_FOUND
    assert snapshot.readme_summary == NOT_FOUND
    assert snapshot.api_endpoints == []
    assert snapshot.env_var_names == []


def test_empty_repository_is_detected(tmp_path):
    assert is_empty_repository(tmp_path) is True
    snapshot = scan_repository(tmp_path)
    assert snapshot.project_name == NOT_FOUND
    assert snapshot.warnings


def test_scan_skips_secret_file_values(tmp_path):
    (tmp_path / "README.md").write_text("# Secret Fixture\n", encoding="utf-8")
    (tmp_path / ".env").write_text(
        "GITHUB_TOKEN=ghp_thisShouldNeverAppearInOutput1234567890\n",
        encoding="utf-8",
    )
    snapshot = scan_repository(tmp_path)
    assert "ghp_" not in snapshot.readme_summary
    assert "GITHUB_TOKEN" not in snapshot.env_var_names
