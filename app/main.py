import os

from dotenv import load_dotenv

from app.config import get_secret


def greet(name: str) -> str:
    return f"Hola, {name}!"


def main() -> None:
    load_dotenv()
    name = os.getenv("APP_NAME", "mundo")
    print(greet(name))
    for key_name in ("OPENAI_API_KEY", "GOOGLE_API_KEY"):
        print(f"{key_name}:", "configurada" if get_secret(key_name) else "no configurada")


if __name__ == "__main__":
    main()
