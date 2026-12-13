"""Carga de prompts desde archivos YAML en esta carpeta.

Formato de un prompt (app/prompts/<nombre>.yaml):

    description: Para que sirve este prompt
    messages:
      - role: system
        content: |
          Instrucciones del asistente.
      - role: placeholder      # opcional: inserta una lista de mensajes
        variable: history
      - role: human
        content: "{texto}"

Las variables entre llaves se rellenan al invocar la cadena.
"""

from functools import lru_cache
from pathlib import Path

import yaml
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

PROMPTS_DIR = Path(__file__).parent

ROLES = {"system", "human", "ai"}


def list_prompts() -> list[str]:
    return sorted(p.stem for p in PROMPTS_DIR.glob("*.yaml"))


@lru_cache
def load_prompt(name: str) -> ChatPromptTemplate:
    path = PROMPTS_DIR / f"{name}.yaml"
    if not path.is_file():
        raise FileNotFoundError(f"No existe el prompt {name!r}. Disponibles: {list_prompts()}")

    spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    messages = []
    for entry in spec["messages"]:
        role = entry["role"]
        if role == "placeholder":
            messages.append(MessagesPlaceholder(entry["variable"], optional=True))
        elif role in ROLES:
            messages.append((role, entry["content"].strip()))
        else:
            raise ValueError(f"Rol desconocido {role!r} en {path.name}")
    return ChatPromptTemplate.from_messages(messages)
