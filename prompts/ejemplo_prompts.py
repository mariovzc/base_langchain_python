"""Prompts de ejemplo. Un archivo por caso de uso; cada uno expone un ChatPromptTemplate.

Reglas: modelos de chat usan ChatPromptTemplate con roles (system/human), nunca
PromptTemplate de texto plano. Para historial, agrega MessagesPlaceholder("history").
"""

from langchain_core.prompts import ChatPromptTemplate

SISTEMA = (
    "Eres un analista de texto preciso. Respondes siempre en español. "
    "Trabaja solo con la información del texto; no inventes datos."
)

HUMANO = """Analiza el siguiente texto:

{texto}"""

ANALISIS_PROMPT = ChatPromptTemplate.from_messages([("system", SISTEMA), ("human", HUMANO)])
