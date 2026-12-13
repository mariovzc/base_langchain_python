from app.checks import model_status, outdated_packages


def test_outdated_detects_newer_version():
    result = outdated_packages(("langchain",), fetch=lambda _: "999.0.0")
    assert result and result[0][0] == "langchain" and result[0][2] == "999.0.0"


def test_outdated_ignores_same_or_unreachable():
    assert outdated_packages(("langchain",), fetch=lambda _: None) == []
    assert outdated_packages(("paquete-inexistente",), fetch=lambda _: "1.0") == []


def test_model_status_found_with_related():
    models = ["gpt-5-mini", "gpt-4o-mini", "gpt-4o", "o3"]
    exists, related = model_status("openai", "gpt-4o-mini", list_models=lambda _: models)
    assert exists
    assert related == ["gpt-5-mini", "gpt-4o"]


def test_model_status_missing():
    exists, related = model_status("openai", "gpt-9", list_models=lambda _: ["gpt-4o"])
    assert not exists and related == ["gpt-4o"]


def test_model_status_provider_error_is_silent():
    def boom(_):
        raise RuntimeError("sin red")

    assert model_status("openai", "gpt-4o", list_models=boom) == (True, [])
