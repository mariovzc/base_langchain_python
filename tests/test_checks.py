from services.checks import model_status, outdated_packages


def test_outdated_detects_newer_version():
    result = outdated_packages(("langchain",), fetch=lambda _: "999.0.0")
    assert result[0][0] == "langchain" and result[0][2] == "999.0.0"


def test_outdated_ignores_unreachable():
    assert outdated_packages(("langchain",), fetch=lambda _: None) == []


def test_model_status():
    models = ["gpt-5-mini", "gpt-4o-mini", "gpt-4o", "o3"]
    assert model_status("gpt-4o-mini", lambda: models) == (True, ["gpt-5-mini", "gpt-4o"])
    assert model_status("gpt-9", lambda: models) == (False, ["gpt-5-mini", "gpt-4o-mini", "gpt-4o"])


def test_model_status_sin_red_calla():
    def boom():
        raise RuntimeError("sin red")

    assert model_status("gpt-4o", boom) == (True, [])
