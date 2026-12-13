import pytest

from app.config import gemini_api_key, get_secret, openai_api_key


def test_get_secret_from_file(tmp_path, monkeypatch):
    secret = tmp_path / "key.txt"
    secret.write_text("sk-file\n")
    monkeypatch.setenv("OPENAI_API_KEY_FILE", str(secret))
    monkeypatch.setenv("OPENAI_API_KEY", "sk-env")
    assert get_secret("OPENAI_API_KEY") == "sk-file"


def test_get_secret_empty_file_falls_back_to_env(tmp_path, monkeypatch):
    secret = tmp_path / "key.txt"
    secret.write_text("\n")
    monkeypatch.setenv("GOOGLE_API_KEY_FILE", str(secret))
    monkeypatch.setenv("GOOGLE_API_KEY", "g-env")
    assert get_secret("GOOGLE_API_KEY") == "g-env"


def test_get_secret_from_env(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY_FILE", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "sk-env")
    assert get_secret("OPENAI_API_KEY") == "sk-env"


@pytest.mark.parametrize(
    ("func", "name"),
    [(openai_api_key, "OPENAI_API_KEY"), (gemini_api_key, "GOOGLE_API_KEY")],
)
def test_required_key_missing(func, name, monkeypatch):
    monkeypatch.delenv(f"{name}_FILE", raising=False)
    monkeypatch.delenv(name, raising=False)
    with pytest.raises(RuntimeError, match=name):
        func()
