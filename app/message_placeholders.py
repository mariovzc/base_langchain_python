from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Eres un experto en análisis de sentimientos. Clasifica cada texto como: POSITIVO, NEGATIVO o NEUTRO.",
        ),
        MessagesPlaceholder(variable_name="ejemplos"),
        ("human", "Texto a analizar: {texto_usuario}"),
    ]
)

ejemplos_sentimientos = [
    HumanMessage(content="Texto a analizar: Me encanta este producto, es increíble"),
    AIMessage(content="POSITIVO"),
    HumanMessage(content="Texto a analizar: El servicio fue terrible, muy decepcionante"),
    AIMessage(content="NEGATIVO"),
    HumanMessage(content="Texto a analizar: El clima está nublado hoy"),
    AIMessage(content="NEUTRO"),
]

mensajes = chat_prompt.format_messages(
    ejemplos=ejemplos_sentimientos, texto_usuario="¡Qué día tan maravilloso!"
)

for m in mensajes:
    print(m.content)
