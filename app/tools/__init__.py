"""Herramientas opcionales para tool calling y agentes (tema 6 del cuaderno).

Una tool es una funcion con type hints y docstring, decorada con @tool. El docstring es
la descripcion que el LLM usa para decidir cuando llamarla: di que hace y cuando usarla.

    from langchain_core.tools import tool

    @tool
    def buscar_usuario(user_id: int) -> str:
        \"\"\"Devuelve los datos de un usuario por id. Usala cuando pidan info de un usuario.\"\"\"
        ...

Para usarlas: llm.bind_tools([buscar_usuario]) dentro de una skill, o un agente con
langgraph.prebuilt.create_react_agent (dependencia: langgraph).

Buenas practicas del cuaderno: pocas tools bien descritas, nombres alfanumericos con
guion bajo, inputs validados, efectos colaterales con confirmacion o dry-run.
"""

TOOLS: list = []  # registra aqui las tools disponibles, p. ej. [buscar_usuario]
