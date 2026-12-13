import pytest

from app.llm import get_chat_model


def test_unknown_provider():
    with pytest.raises(ValueError, match="Proveedor desconocido"):
        get_chat_model(provider="otro")


def test_openai_from_env(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("LLM_MODEL", "gpt-test")
    monkeypatch.setenv("LLM_TEMPERATURE", "0.7")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    llm = get_chat_model()
    assert llm.model_name == "gpt-test"
    assert llm.temperature == 0.7
