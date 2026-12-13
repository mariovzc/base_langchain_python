import pytest

from app.skills import SKILLS, get_skill
from app.skills.base import Skill
from app.skills.resumir import Resumen


def test_registry_names_match():
    for name, skill in SKILLS.items():
        assert name == skill.name


def test_get_skill_unknown():
    with pytest.raises(KeyError, match="no_existe"):
        get_skill("no_existe")


def test_resumir_returns_schema(fake_llm):
    llm = fake_llm(
        structured={"resumen": "ok", "sentimiento": "positivo", "palabras_clave": ["a", "b", "c"]}
    )
    result = get_skill("resumir").run(llm, texto="me gusto la pelicula")
    assert isinstance(result, Resumen)
    assert result.sentimiento == "positivo"


def test_skill_without_schema_returns_text(fake_llm):
    skill = Skill(name="eco", description="", prompt="resumir")
    assert skill.run(fake_llm("hola"), texto="x") == "hola"


def test_chat_accepts_history(fake_llm):
    from langchain_core.messages import AIMessage, HumanMessage

    history = [HumanMessage("hola"), AIMessage("hola, ¿que tal?")]
    assert get_skill("chat").run(fake_llm("bien"), texto="¿y tu?", history=history) == "bien"


def test_chat_history_is_optional(fake_llm):
    assert get_skill("chat").run(fake_llm("ok"), texto="hola") == "ok"
