from docs_sync.redactor import assert_no_secrets, is_secret_file, redact_text


def test_is_secret_file_detects_env_and_keys():
    assert is_secret_file(".env")
    assert is_secret_file("id_rsa")
    assert is_secret_file("server.pem")
    assert not is_secret_file(".env.example")


def test_redact_text_replaces_token_patterns():
    text = "token=ghp_abcdefghijklmnopqrstuvwxyz123456"
    assert "[REDACTED]" in redact_text(text)
    assert "ghp_" not in redact_text(text)


def test_assert_no_secrets_flags_private_key_block():
    hits = assert_no_secrets("-----BEGIN RSA PRIVATE KEY-----\nABC\n")
    assert hits
