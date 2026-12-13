import streamlit as st
from langchain.schema import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# configurar pagina de la app
st.set_page_config(page_title="Chatbot de Ejemplo", page_icon="🤖")
st.title("Chatbot Basico de prueba 🤖")
st.markdown("Este es un chatbot de ejemplo con langchain, escribe tu mensaje para iniciar")

with st.sidebar:
    st.header("Configuración")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    chat_model = ChatOpenAI(model="gpt-4o-mini", temperature=temperature)

    personalidad = st.selectbox(
        "Personalidad del Asistente",
        [
            "Útil y amigable",
            "Profesional y formal",
            "Casual y relajado",
            "Experto técnico",
            "Creativo y divertido",
        ],
    )
    system_messages: dict[str, str] = {
        "Útil y amigable": "Eres un asistente útil y amigable llamado ChatBot Pro. Responde de manera clara y concisa.",
        "Profesional y formal": "Eres un asistente profesional y formal. Proporciona respuestas precisas y bien estructuradas.",
        "Casual y relajado": "Eres un asistente casual y relajado. Habla de forma natural y amigable, como un buen amigo.",
        "Experto técnico": "Eres un asistente experto técnico. Proporciona respuestas detalladas con precisión técnica.",
        "Creativo y divertido": "Eres un asistente creativo y divertido. Usa analogías, ejemplos creativos y mantén un tono alegre.",
    }

    chat_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_messages[personalidad]),
            ("human", "Historial de conversación:\n{record}\n\nPregunta actual: {message}"),
        ]
    )


if st.button("🗑️ Nueva conversación"):
    st.session_state.messages = []
    st.rerun()


chain = chat_prompt | chat_model


# iniciar historial de chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# mostrar mensajes previos en la interfaz
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        # omitimos este mensaje si es del sistema
        continue
    role = "assistant" if isinstance(msg, AIMessage) else "user"

    with st.chat_message(role):
        st.markdown(msg.content)

# dibujar chat
question = st.chat_input("Escribe tu mensaje: ")

# mostramos la pregunta si el usuario lleno algo
if question:
    with st.chat_message("user"):
        st.markdown(question)
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""
            # ¡Aquí está la magia del streaming!
            for chunk in chain.stream({"message": question, "record": st.session_state.messages}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "▌")  # El cursor parpadeante
            response_placeholder.markdown(full_response)
        st.session_state.messages.append(HumanMessage(content=question))
        st.session_state.messages.append(AIMessage(content=full_response))
    except Exception as e:
        # ¿Qué tipo de errores podrían ocurrir aquí?
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verifica que tu API Key de OpenAI esté configurada correctamente.")
