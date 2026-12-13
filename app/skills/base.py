"""Definicion de una skill.

Una skill es la unidad de trabajo del proyecto: junta un prompt, un esquema de
salida opcional y el modelo, y expone una cadena lista para invocar.
"""

from dataclasses import dataclass

from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable
from pydantic import BaseModel

from app.llm import get_chat_model
from app.prompts import load_prompt


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    prompt: str
    output_schema: type[BaseModel] | None = None

    def build(self, llm: BaseChatModel | None = None) -> Runnable:
        """Arma la cadena prompt | modelo. Recibe un llm para tests o para forzar proveedor."""
        llm = llm or get_chat_model()
        prompt = load_prompt(self.prompt)
        if self.output_schema is not None:
            model = llm.with_structured_output(self.output_schema, method="function_calling")
            return prompt | model
        return prompt | llm | StrOutputParser()

    def run(self, llm: BaseChatModel | None = None, **inputs):
        return self.build(llm).invoke(inputs)
