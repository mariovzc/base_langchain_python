# Guia del proyecto

Plantilla base para proyectos con LangChain. Lee esto antes de tocar codigo.

## Entorno

- Todo corre en Docker. No hay venv local. Usa `make <comando>`; `make help` lista todos.
- Las API keys viven en `secrets/*.txt` y se exponen como variables de entorno dentro del
  contenedor (`OPENAI_API_KEY`, `GOOGLE_API_KEY`). Nunca las pongas en codigo ni en commits.
- Proveedor y modelo se eligen en `.env` (`LLM_PROVIDER`, `LLM_MODEL`, `LLM_TEMPERATURE`).

## Estructura

```
app/llm.py          fabrica del modelo de chat; unico lugar que conoce a los proveedores
app/prompts/*.yaml  prompts como datos; un archivo por prompt
app/prompts/        cargador: load_prompt("nombre") -> ChatPromptTemplate
app/skills/base.py  clase Skill: prompt + esquema de salida + modelo = cadena
app/skills/<x>.py   una skill por archivo, exporta SKILL
app/skills/         registro SKILLS; toda skill nueva se agrega ahi
app/main.py         CLI: lista y ejecuta skills
tests/conftest.py   FakeChatModel para probar skills sin llamar a la API
```

## Convenciones

- **Prompts en YAML, no en strings de Python.** Asi se revisan y versionan como texto y
  cualquiera del equipo puede editarlos sin tocar codigo.
- **Modelos de chat usan `ChatPromptTemplate`** con roles (system, human, placeholder).
  No uses `PromptTemplate` de texto plano con modelos de chat.
- **Salida estructurada con Pydantic.** Si la skill devuelve datos, define un `BaseModel`
  y pasalo en `output_schema`. Usa `Literal[...]` para campos con opciones fijas.
- **Las skills no instancian modelos.** Reciben el llm por parametro o usan `get_chat_model()`.
  Eso permite cambiar de proveedor por `.env` y testear con un modelo falso.
- **Toda skill tiene test.** Usa la fixture `fake_llm` de `tests/conftest.py`; los tests
  nunca llaman a una API real.
- `ruff` formatea y revisa (`make lint`, `make format`). Linea de 100 caracteres.

## Crear una skill nueva

1. Prompt: `app/prompts/<nombre>.yaml` con `messages` (system, human, placeholder opcional).
2. Skill: copia `app/skills/resumir.py`, define el esquema Pydantic si aplica y el `SKILL`.
3. Registro: importa el modulo y agrega `SKILL` a la tupla en `app/skills/__init__.py`.
4. Test: copia `tests/test_skills.py::test_resumir_returns_schema` para la nueva skill.
5. Prueba: `make run ARGS='<nombre> "texto de prueba"'`.

## Mapa del cuaderno de trabajo (curso LangChain) al proyecto

| Tema del cuaderno                          | Donde vive aqui                                    |
|--------------------------------------------|----------------------------------------------------|
| 1. Proveedores, credenciales, LCEL         | `app/llm.py`, `.env`, `Skill.build` (prompt \| llm) |
| 2. ChatPromptTemplate, placeholders        | `app/prompts/*.yaml` + `app/prompts/__init__.py`   |
| 2. Pydantic y salida estructurada          | `output_schema` en cada skill (ej. `resumir`)      |
| 2. RunnableParallel, batch                 | `skill.build().batch([...])`; combinar en una skill |
| 3. RAG (loaders, splitters, Chroma)        | pendiente: `app/services/rag.py` + script de ingesta |
| 4. LangGraph (estado, nodos, routing)      | pendiente: `app/graphs/<flujo>.py`                 |
| 5. Memoria (MemorySaver, trim_messages)    | `history` en prompt `chat`; LangGraph para sesiones |
| 6. Tools y agentes                         | pendiente: `app/tools/` + `llm.bind_tools`         |

Las filas "pendiente" son la carpeta sugerida cuando el proyecto llegue a ese tema; no
crees la carpeta hasta que haga falta.

## Ideas para extender

- **Historial de chat:** agrega `- role: placeholder / variable: history` al prompt y pasa
  una lista de `HumanMessage`/`AIMessage` en `history`.
- **Herramientas (tools):** define funciones con `@tool` y usa `llm.bind_tools([...])` dentro
  de una skill; el patron de `Skill.build` admite reemplazar la cadena.
- **RAG sobre documentos propios:** carga, trocea e indexa en un vector store local (Chroma)
  en un script aparte; la skill recibe los fragmentos recuperados en una variable `contexto`.
- **Interfaz:** `make streamlit STREAMLIT_APP=app/ui.py` para una UI de chat sobre una skill.
- **Evaluacion:** guarda casos de entrada/salida esperada en `tests/casos/` y compara con
  la salida de la skill; util para no romper prompts al editarlos.
