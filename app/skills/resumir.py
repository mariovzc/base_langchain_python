"""Skill de ejemplo: resumen con salida estructurada.

Copia este archivo para crear una skill nueva y registrala en skills/__init__.py.
"""

from typing import Literal

from pydantic import BaseModel, Field

from app.skills.base import Skill


class Resumen(BaseModel):
    resumen: str = Field(description="Resumen del texto en una o dos frases")
    sentimiento: Literal["positivo", "neutro", "negativo"]
    palabras_clave: list[str] = Field(description="Entre 3 y 5 palabras clave")


SKILL = Skill(
    name="resumir",
    description="Resume un texto y extrae sentimiento y palabras clave",
    prompt="resumir",
    output_schema=Resumen,
)
