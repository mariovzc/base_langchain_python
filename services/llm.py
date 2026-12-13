"""Modelo de chat. Unico lugar que lo construye; modelo y temperatura salen de .env."""

import os

from langchain_openai import ChatOpenAI


def get_chat_model() -> ChatOpenAI:
    return ChatOpenAI(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        temperature=float(os.getenv("LLM_TEMPERATURE", "0.2")),
    )
