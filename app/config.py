import os
from pathlib import Path


def get_secret(name: str, default: str | None = None) -> str | None:
    """Lee un secret desde <NAME>_FILE (Docker secret) o desde la variable <NAME>."""
    file_path = os.getenv(f"{name}_FILE")
    if file_path and Path(file_path).is_file():
        value = Path(file_path).read_text().strip()
        if value:
            return value
    return os.getenv(name, default)


def _require(name: str, filename: str) -> str:
    key = get_secret(name)
    if not key:
        raise RuntimeError(
            f"Falta {name}: crea secrets/{filename} "
            f"(ver secrets/{filename}.example) o defínela en .env"
        )
    return key


def openai_api_key() -> str:
    return _require("OPENAI_API_KEY", "openai_api_key.txt")


def gemini_api_key() -> str:
    return _require("GOOGLE_API_KEY", "gemini_api_key.txt")
