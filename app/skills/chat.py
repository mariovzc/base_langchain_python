"""Skill de ejemplo: chat con historial, salida en texto.

Uso:
    from langchain_core.messages import AIMessage, HumanMessage
    history = [HumanMessage("hola"), AIMessage("Hola, ¿en que te ayudo?")]
    SKILL.run(texto="¿que te dije antes?", history=history)

`history` es opcional: sin el, es una pregunta suelta.
"""

from app.skills.base import Skill

SKILL = Skill(
    name="chat",
    description="Responde en conversacion, con historial opcional en `history`",
    prompt="chat",
)
