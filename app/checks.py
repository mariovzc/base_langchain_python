"""Verificaciones de entorno: librerias desactualizadas y modelo configurado.

Se ejecutan al arrancar el CLI (desactivable con CHECK_UPDATES=0) y con `make check`.
Nunca interrumpen la ejecucion: solo devuelven avisos.
"""

import json
import os
import urllib.request
from collections.abc import Callable
from importlib.metadata import PackageNotFoundError, version

from packaging.version import Version

PACKAGES = ("langchain", "langchain-core", "langchain-openai", "langchain-google-genai")
TIMEOUT = 3


def fetch_latest_version(package: str) -> str | None:
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{package}/json", timeout=TIMEOUT) as r:
            return json.load(r)["info"]["version"]
    except Exception:
        return None


def outdated_packages(
    packages: tuple[str, ...] = PACKAGES,
    fetch: Callable[[str], str | None] = fetch_latest_version,
) -> list[tuple[str, str, str]]:
    """Devuelve (paquete, instalada, ultima) para cada paquete con version nueva disponible."""
    result = []
    for name in packages:
        try:
            installed = version(name)
        except PackageNotFoundError:
            continue
        latest = fetch(name)
        if latest and Version(latest) > Version(installed):
            result.append((name, installed, latest))
    return result


def list_provider_models(provider: str) -> list[str]:
    """Ids de modelos disponibles en el proveedor, los mas recientes primero cuando se sabe."""
    if provider == "openai":
        from openai import OpenAI

        models = sorted(OpenAI().models.list(), key=lambda m: m.created, reverse=True)
        return [m.id for m in models]

    from google import genai

    return [m.name.removeprefix("models/") for m in genai.Client().models.list()]


def model_status(
    provider: str,
    model: str,
    list_models: Callable[[str], list[str]] = list_provider_models,
) -> tuple[bool, list[str]]:
    """(existe el modelo?, modelos recientes de la misma familia)."""
    try:
        available = list_models(provider)
    except Exception:
        return True, []
    family = model.rstrip("0123456789.-").split("-")[0]
    related = [m for m in available if m.startswith(family) and m != model][:5]
    return model in available, related


def run_checks() -> list[str]:
    warnings = []
    for name, installed, latest in outdated_packages():
        warnings.append(f"{name} {installed} -> hay {latest} disponible")

    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    model = os.getenv("LLM_MODEL")
    if model:
        exists, related = model_status(provider, model)
        if not exists:
            hint = f" Similares: {', '.join(related)}" if related else ""
            warnings.append(f"el modelo {model!r} no aparece en {provider}.{hint}")
        elif related:
            warnings.append(f"modelo {model!r} ok; otros recientes: {', '.join(related)}")
    return warnings
