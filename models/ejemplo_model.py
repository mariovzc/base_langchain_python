"""Esquema de salida de ejemplo. Copia este archivo para cada contrato nuevo con el LLM.

Buenas practicas (cuaderno, tema 2): descripcion en cada campo, tipos explicitos,
`Literal` para opciones fijas, rangos con ge/le.
"""

from typing import Literal

from pydantic import BaseModel, Field


class AnalisisTexto(BaseModel):
    resumen: str = Field(description="Resumen del texto en una o dos frases.")
    sentimiento: Literal["positivo", "neutro", "negativo"] = Field(
        description="Sentimiento general del texto."
    )
    palabras_clave: list[str] = Field(description="Entre 3 y 5 palabras clave del texto.")
