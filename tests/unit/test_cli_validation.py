import pytest

from docs_sync.cli import validate_github_slug, validate_output_path, validate_path


def test_validate_path_rejects_missing(tmp_path):
    with pytest.raises(ValueError, match="does not exist"):
        validate_path(str(tmp_path / "missing"))


def test_validate_path_rejects_file(tmp_path):
    file_path = tmp_path / "notes.txt"
    file_path.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="not a directory"):
        validate_path(str(file_path))


def test_validate_path_accepts_directory(tmp_path):
    assert validate_path(str(tmp_path)) == tmp_path.resolve()


def test_validate_github_slug_rejects_invalid():
    with pytest.raises(ValueError, match="owner/name"):
        validate_github_slug("not a slug")


def test_validate_github_slug_accepts_owner_name():
    assert validate_github_slug("acme/demo-service") == "acme/demo-service"


def test_validate_output_path_requires_markdown():
    with pytest.raises(ValueError, match="markdown"):
        validate_output_path("out.txt")
