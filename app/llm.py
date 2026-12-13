"""Fabrica de modelos de chat.

El proveedor y el modelo se eligen por variables de entorno para que las skills
no dependan de un vendor concreto:

    LLM_PROVIDER=openai|gemini   (default: openai)
    LLM_MODEL=<nombre>           (default segun proveedor)
    LLM_TEMPERATURE=0.0..1.0     (default: 0.2)
"""

import os

from langchain_core.language_models import BaseChatModel

DEFAULT_MODELS = {
    "openai": "gpt-4o-mini",
    "gemini": "gemini-2.5-flash",
}


def get_chat_model(
    provider: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
) -> BaseChatModel:
    provider = (provider or os.getenv("LLM_PROVIDER", "openai")).lower()
    if provider not in DEFAULT_MODELS:
        raise ValueError(
            f"Proveedor desconocido: {provider!r}. Opciones: {', '.join(DEFAULT_MODELS)}"
        )
    model = model or os.getenv("LLM_MODEL") or DEFAULT_MODELS[provider]
    if temperature is None:
        temperature = float(os.getenv("LLM_TEMPERATURE", "0.2"))

    if provider == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=model, temperature=temperature)

    from langchain_google_genai import ChatGoogleGenerativeAI

    return ChatGoogleGenerativeAI(model=model, temperature=temperature)
