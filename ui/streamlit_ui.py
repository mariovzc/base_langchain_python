"""Interfaz Streamlit minima. Solo presentacion: la logica vive en services/."""

import streamlit as st
from dotenv import load_dotenv

from services.ejemplo_service import analizar_texto


def main() -> None:
    load_dotenv()
    st.set_page_config(page_title="Plantilla LangChain", page_icon="🧩")
    st.title("Plantilla LangChain")
    st.markdown("Ejemplo base: analiza un texto y devuelve resumen, sentimiento y palabras clave.")

    texto = st.text_area("Texto de entrada", height=200)

    if st.button("Analizar", type="primary", disabled=not texto.strip()):
        with st.spinner("Procesando..."):
            try:
                resultado = analizar_texto(texto)
            except Exception as e:
                st.error(f"Error: {e}")
            else:
                st.metric("Sentimiento", resultado.sentimiento)
                st.write(resultado.resumen)
                st.write(", ".join(resultado.palabras_clave))
                with st.expander("JSON"):
                    st.json(resultado.model_dump())


if __name__ == "__main__":
    main()
