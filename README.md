# Plantilla base LangChain

Proyecto base en Python para construir asistentes con LangChain. Corre en Docker,
separa prompts de codigo y organiza el trabajo en *skills* reutilizables.

Las convenciones y la guia para extenderlo estan en [CLAUDE.md](CLAUDE.md).

## Requisitos

- Docker y Docker Compose
- make

## Arranque

```bash
cp .env.example .env   # elige proveedor y modelo
make secrets           # guarda tus API keys
make build             # construye la imagen
make run               # lista las skills disponibles
make run ARGS='resumir "Me gusto la pelicula aunque es larga"'
make test              # tests (no llaman a la API)
```

Otros comandos: `make help`.

## Estructura

```text
app/
  llm.py          fabrica del modelo (OpenAI o Gemini, segun .env)
  prompts/        prompts en YAML + cargador
  skills/         skills: prompt + esquema de salida + modelo
  main.py         CLI para listar y ejecutar skills
tests/            pytest con un modelo falso
secrets/          API keys (ignoradas por git)
Dockerfile, docker-compose.yml, docker-entrypoint.sh, Makefile
```

## Ejemplos incluidos

| Skill     | Entrada                    | Salida                          | Muestra                               |
|-----------|----------------------------|---------------------------------|---------------------------------------|
| `resumir` | `texto`                    | objeto Pydantic (`Resumen`)     | salida estructurada, `Literal`        |
| `chat`    | `texto`, `history` opcional | texto                           | `MessagesPlaceholder` para historial  |

Copia uno de los dos como molde: `app/skills/<nombre>.py` + `app/prompts/<nombre>.yaml`.

## Secrets (API keys)

Las keys se montan como Docker secrets y el entrypoint las exporta como variables de
entorno dentro del contenedor.

| Proveedor | Archivo                      | Variable         |
|-----------|------------------------------|------------------|
| OpenAI    | `secrets/openai_api_key.txt` | `OPENAI_API_KEY` |
| Gemini    | `secrets/gemini_api_key.txt` | `GOOGLE_API_KEY` |

`make secrets` las pide por consola. Como alternativa puedes definirlas en `.env`.

## Agregar dependencias

Edita `dependencies` en `pyproject.toml` y vuelve a correr `make build`.
