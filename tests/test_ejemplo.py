import pytest
from pydantic import ValidationError

from models.ejemplo_model import AnalisisTexto
from prompts.ejemplo_prompts import ANALISIS_PROMPT
from services.ejemplo_service import analizar_texto


def test_prompt_variables():
    assert ANALISIS_PROMPT.input_variables == ["texto"]
    mensajes = ANALISIS_PROMPT.format_messages(texto="hola mundo")
    assert mensajes[-1].content.endswith("hola mundo")


def test_model_rechaza_sentimiento_invalido():
    with pytest.raises(ValidationError):
        AnalisisTexto(resumen="x", sentimiento="feliz", palabras_clave=[])


def test_analizar_texto_devuelve_modelo(fake_llm):
    llm = fake_llm(
        structured={"resumen": "ok", "sentimiento": "positivo", "palabras_clave": ["a", "b"]}
    )
    resultado = analizar_texto("me gusto la pelicula", llm)
    assert isinstance(resultado, AnalisisTexto)
    assert resultado.sentimiento == "positivo"
