# langchain_example

Proyecto base de Python que corre dentro de Docker.

## Requisitos

- Docker y Docker Compose
- make

## Uso rapido

```bash
cp .env.example .env   # configura tus variables
make build             # construye la imagen
make run               # ejecuta app/main.py
make test              # corre los tests
make streamlit         # Streamlit en http://localhost:8501 (STREAMLIT_APP=ruta/al/script.py)
make shell             # bash dentro del contenedor
make python            # REPL de IPython dentro del contenedor
make help              # lista todos los comandos
```

## Agregar dependencias

Edita `dependencies` en `pyproject.toml` y vuelve a correr `make build`.

## Estructura

```
app/        codigo de la aplicacion
tests/      tests con pytest
Dockerfile  imagen de Python 3.12
Makefile    atajos para docker compose
```

## Secrets (API keys)

Las keys se montan como Docker secrets en `/run/secrets/<nombre>` y la app las lee
con `app.config.openai_api_key()` y `app.config.gemini_api_key()`.

| Secret | Archivo                      | Variable alternativa |
|--------|------------------------------|----------------------|
| OpenAI | `secrets/openai_api_key.txt` | `OPENAI_API_KEY`     |
| Gemini | `secrets/gemini_api_key.txt` | `GOOGLE_API_KEY`     |

```bash
make secrets                          # pide las keys que falten
# o manualmente:
echo "sk-..." > secrets/openai_api_key.txt
echo "AIza..." > secrets/gemini_api_key.txt
```

Los archivos estan en `.gitignore`. Como alternativa puedes definir las variables en `.env`;
el secret tiene prioridad si existe y no esta vacio.
