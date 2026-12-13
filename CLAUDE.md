# Guia del proyecto

Plantilla minima para proyectos con LangChain. Crece solo cuando hace falta.

## Reglas

- Todo corre en Docker, sin venv local. `make help` lista los comandos.
- API keys en `secrets/*.txt`; dentro del contenedor llegan como `OPENAI_API_KEY`.
  Nunca en codigo ni en commits.
- Modelo y temperatura en `.env` (`LLM_MODEL`, `LLM_TEMPERATURE`).
- LangChain 1.x: `langchain.schema`, `langchain.prompts` y `LLMChain` ya no existen.
  Usa `langchain_core.*` y `prompt | llm`.
- `ruff` formatea y revisa (`make lint`, `make format`). Linea de 100 caracteres.

## Estructura

```text
app.py                      streamlit run app.py
models/ejemplo_model.py     Pydantic: que esperas del LLM (empieza por aqui)
prompts/ejemplo_prompts.py  ChatPromptTemplate con roles system/human
services/ejemplo_service.py prompt | llm.with_structured_output(Modelo)
services/llm.py             construye el ChatOpenAI desde .env
services/checks.py          make check: versiones de LangChain y del modelo
ui/streamlit_ui.py          interfaz delgada: llama a services y pinta
tests/                      pytest con un modelo falso; nunca llaman a la API
```

## Caso de uso nuevo

Copia los `ejemplo_*` y renombralos: modelo -> prompt -> servicio -> test -> UI.
La UI no construye prompts ni cadenas; solo llama a una funcion de `services/`.

## Cuando crezca

Agrega lo que necesites, no antes: `services/rag.py` para documentos propios (chroma,
pypdf), `MessagesPlaceholder("history")` para memoria, `llm.bind_tools` para tools,
LangGraph para flujos con decisiones, otro proveedor en `services/llm.py`.
