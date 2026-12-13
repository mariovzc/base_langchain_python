import json
from typing import Any

from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI

# Configuración del modelo
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def preprocess_text(text: str) -> str:
    """Limpia el texto eliminando espacios extras y limitando longitud"""
    # Pista: usa .strip() para eliminar espacios
    # Pista: limita a 500 caracteres con slicing [:500]
    return text.strip()[:500]


# Convertir la función en un Runnable
preprocessor = RunnableLambda(preprocess_text)


def generate_summary(text: str):
    """Genera un resumen conciso del texto"""
    prompt = f"Resume en una sola oración sin perder el sentido del texto: {text}"
    response = llm.invoke(prompt)
    return response.content


summary_branch = RunnableLambda(generate_summary)


def analyze_sentiment(text: str) -> dict[str, str]:
    """Analiza el sentimiento y devuelve resultado estructurado"""
    prompt = f"""Analiza el sentimiento del siguiente texto.
    Responde ÚNICAMENTE en formato JSON válido:
    {{"sentimiento": "positivo|negativo|neutro", "razon": "justificación breve"}}
    Texto: {text}"""

    response = llm.invoke(prompt)
    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        return {"sentimiento": "neutro", "razon": "Error en análisis"}


sentiment_branch = RunnableLambda(analyze_sentiment)


def merge_results(data: dict[str, Any]) -> dict[str, Any]:
    """Combina los resultados de ambas ramas en un formato unificado"""
    return {
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"],
    }


merger = RunnableLambda(merge_results)


parallel_analysis = RunnableParallel(
    {"resumen": summary_branch, "sentimiento_data": sentiment_branch}
)

chain = preprocessor | parallel_analysis | merger

reviews_batch: list[str] = [
    "¡Me encanta este producto! Funciona perfectamente y llegó muy rápido.",
    "El servicio al cliente fue terrible, nadie me ayudó con mi problema.",
    "El clima está nublado hoy, probablemente llueva más tarde.",
]

resultado_batch = chain.batch(reviews_batch)

print(resultado_batch)
