import pytest

from app.prompts import list_prompts, load_prompt


def test_every_prompt_loads():
    assert list_prompts(), "debe existir al menos un prompt"
    for name in list_prompts():
        load_prompt(name)


def test_resumir_prompt_has_texto_variable():
    prompt = load_prompt("resumir")
    assert "texto" in prompt.input_variables
    messages = prompt.format_messages(texto="hola mundo")
    assert messages[-1].content.endswith("hola mundo")


def test_unknown_prompt():
    with pytest.raises(FileNotFoundError, match="no_existe"):
        load_prompt("no_existe")
