"""Servicio de ejemplo: prompt | modelo con salida estructurada.

Patron a copiar para cada caso de uso:
    1. Un modelo Pydantic en models/ (contrato de salida).
    2. Un ChatPromptTemplate en prompts/.
    3. Una funcion aqui que arma la cadena y la invoca.
La UI solo llama a esta funcion; nunca construye prompts ni cadenas.
"""

from langchain_core.language_models import BaseChatModel

from models.ejemplo_model import AnalisisTexto
from prompts.ejemplo_prompts import ANALISIS_PROMPT
from services.llm import get_chat_model


def crear_cadena(llm: BaseChatModel | None = None):
    """Recibe un llm opcional para tests o para forzar proveedor."""
    llm = llm or get_chat_model()
    return ANALISIS_PROMPT | llm.with_structured_output(AnalisisTexto)


def analizar_texto(texto: str, llm: BaseChatModel | None = None) -> AnalisisTexto:
    return crear_cadena(llm).invoke({"texto": texto})
