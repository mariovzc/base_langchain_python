from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


class AnalisisTexto(BaseModel):
    resumen: str = Field(description="Resumen breve del texto.")
    sentimiento: str = Field(description="Sentimiento del texto (Positivo, neutro o negativo)")
    palabras_clave: list[str] = Field(description="Lista de palabras clave del texto")


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.6)

structured_llm = llm.with_structured_output(AnalisisTexto, method="function_calling")

texto_prueba = "Me gusto la nueva pelicula de accion aunque es bastante aburrida"

resultado = structured_llm.invoke(f"Analiza el siguiente texto {texto_prueba}")

print(resultado.model_dump_json())
