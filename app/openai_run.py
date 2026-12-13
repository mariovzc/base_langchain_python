from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-5.4-mini-2026-03-17", temperature=0.7)

pregunta = "en que año llego el ser humano a la luna por primera vez?"
print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("respuesta del modelo: ", respuesta.content)
