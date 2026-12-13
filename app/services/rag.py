"""Esqueleto opcional de RAG (tema 3 del cuaderno). No se usa hasta que lo completes.

Flujo de ingesta:   cargar -> trocear -> embeddings -> indexar en vector store
Flujo de consulta:  pregunta -> retriever -> contexto -> skill con variable `contexto`

Dependencias a agregar en pyproject.toml cuando lo actives:
    langchain-community, langchain-chroma, pypdf

Parametros orientativos del cuaderno:
    chunk_size 800-1200, chunk_overlap 10-20 %, k entre 3 y 8, mismo modelo de
    embeddings para indexar y consultar.
"""

from pathlib import Path


def ingest(source_dir: Path, persist_dir: Path) -> int:
    """Carga los documentos de `source_dir`, los trocea e indexa en `persist_dir`.

    Devuelve el numero de fragmentos indexados.
    """
    # TODO: PyPDFDirectoryLoader(source_dir).load()
    # TODO: RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150).split_documents
    # TODO: Chroma.from_documents(chunks, embedding=..., persist_directory=str(persist_dir))
    raise NotImplementedError("RAG no configurado; ver docstring del modulo")


def get_retriever(persist_dir: Path, k: int = 4):
    """Abre el indice ya creado y devuelve un retriever (`.invoke(pregunta)` -> documentos)."""
    # TODO: Chroma(persist_directory=str(persist_dir), embedding_function=...)
    # TODO: .as_retriever(search_type="mmr", search_kwargs={"k": k})
    raise NotImplementedError("RAG no configurado; ver docstring del modulo")


def format_docs(docs) -> str:
    """Convierte documentos recuperados en texto para la variable `contexto` del prompt."""
    return "\n\n".join(f"[{d.metadata.get('source', '?')}] {d.page_content}" for d in docs)
