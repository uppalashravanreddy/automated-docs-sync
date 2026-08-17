from docs_sync.quality import check_document_quality
from docs_sync.renderer import render_documentation
from docs_sync.scanner import scan_repository
from tests.conftest import fixture_path


def test_quality_check_passes_for_happy_path():
    snapshot = scan_repository(fixture_path("happy_repo"))
    markdown = render_documentation(snapshot)
    assert check_document_quality(markdown) == []


def test_quality_check_flags_missing_heading_and_secrets():
    issues = check_document_quality("token=ghp_abcdefghijklmnopqrstuvwxyz123456")
    assert any("Missing top-level title" in issue for issue in issues)
    assert any("secret-like" in issue for issue in issues)
