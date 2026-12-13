"""Esqueleto opcional de un grafo LangGraph. No se usa hasta que lo completes.

Patron del cuaderno:
    1. Define el estado (TypedDict).
    2. Declara nodos: funciones (state) -> dict parcial.
    3. Conecta con add_edge / add_conditional_edges desde START hasta END.
    4. Compila una vez con un checkpointer (MemorySaver o SqliteSaver) y reutiliza.
    5. Invoca con config={"configurable": {"thread_id": ...}} para aislar sesiones.
"""

from typing import TypedDict


class State(TypedDict, total=False):
    pregunta: str
    respuesta: str


def responder(state: State) -> dict:
    """Nodo de ejemplo: aqui iria una skill o un llm.invoke."""
    # TODO: from app.skills import get_skill; get_skill("chat").run(texto=state["pregunta"])
    return {"respuesta": f"(pendiente) {state.get('pregunta', '')}"}


def build_graph():
    """Construye y compila el grafo. Requiere `langgraph` instalado."""
    # TODO:
    # from langgraph.graph import END, START, StateGraph
    # g = StateGraph(State)
    # g.add_node("responder", responder)
    # g.add_edge(START, "responder")
    # g.add_edge("responder", END)
    # return g.compile()
    raise NotImplementedError("LangGraph no configurado; ver docstring del modulo")
