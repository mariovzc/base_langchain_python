# base_langchain_python

Plantilla minima para proyectos con LangChain y Streamlit en Docker.
Estructura del curso: `models/`, `prompts/`, `services/`, `ui/`. Convenciones en [CLAUDE.md](CLAUDE.md).

## Arranque

```bash
cp .env.example .env
make secrets      # guarda tu OPENAI_API_KEY
make build
make run          # http://localhost:8501
make test
make check        # avisa si LangChain o el modelo estan desactualizados
```

## Nuevo proyecto desde esta plantilla

```bash
git clone git@github.com:mariovzc/base_langchain_python.git mi_proyecto
cd mi_proyecto
git remote rename origin template
git remote add origin <url-del-repo-nuevo>
```

Cambia `name` en `pyproject.toml`, `container_name` en `docker-compose.yml` y el titulo
de este README. Para traer mejoras de la plantilla: `git pull template main`.

## Secrets

`make secrets` guarda las keys en `secrets/*.txt` (ignorados por git) y el contenedor las
expone como `OPENAI_API_KEY` y `GOOGLE_API_KEY`.
