"""make check: avisa si LangChain tiene version nueva o si LLM_MODEL ya no existe en OpenAI.

Solo imprime avisos; sin red, calla.
"""

import json
import os
import urllib.request
from collections.abc import Callable
from importlib.metadata import PackageNotFoundError, version

from packaging.version import Version

PACKAGES = ("langchain", "langchain-core", "langchain-openai")


def fetch_latest_version(package: str) -> str | None:
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{package}/json", timeout=3) as r:
            return json.load(r)["info"]["version"]
    except Exception:
        return None


def outdated_packages(
    packages: tuple[str, ...] = PACKAGES,
    fetch: Callable[[str], str | None] = fetch_latest_version,
) -> list[tuple[str, str, str]]:
    """(paquete, instalada, ultima) por cada paquete con version nueva."""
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


def list_openai_models() -> list[str]:
    from openai import OpenAI

    models = sorted(OpenAI().models.list(), key=lambda m: m.created, reverse=True)
    return [m.id for m in models]


def model_status(
    model: str, list_models: Callable[[], list[str]] = list_openai_models
) -> tuple[bool, list[str]]:
    """(existe el modelo?, hasta 5 modelos recientes de la misma familia)."""
    try:
        available = list_models()
    except Exception:
        return True, []
    family = model.split("-")[0]
    related = [m for m in available if m.startswith(family) and m != model][:5]
    return model in available, related


def run_checks() -> list[str]:
    avisos = [f"{n} {i} -> hay {latest} disponible" for n, i, latest in outdated_packages()]
    model = os.getenv("LLM_MODEL")
    if model:
        exists, related = model_status(model)
        if not exists:
            avisos.append(f"el modelo {model!r} no existe. Similares: {', '.join(related)}")
        elif related:
            avisos.append(f"modelo {model!r} ok; otros recientes: {', '.join(related)}")
    return avisos


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    avisos = run_checks()
    print("\n".join(f"[aviso] {a}" for a in avisos) if avisos else "Todo actualizado")
